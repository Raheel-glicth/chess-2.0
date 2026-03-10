from __future__ import annotations

import json

import httpx

from app.core.config import get_settings


def build_coaching_insight(
    display_name: str,
    weakness_profile_json: str,
    analytics_snapshot: dict[str, float | int | str],
) -> tuple[str, str]:
    settings = get_settings()
    profile = json.loads(weakness_profile_json)

    fallback_summary = (
        f"{display_name}, your primary pattern is {profile['primary_pattern']} with "
        f"{profile['weakest_phase']} as the weakest phase."
    )
    fallback_plan = "\n".join(
        [
            "1. Tactical block: 20 minutes/day of forcing-line exercises.",
            "2. Endgame block: 15 minutes/day of king-pawn and rook fundamentals.",
            "3. Weekly review: annotate one lost game and one won game.",
            f"4. Track target: raise average accuracy above {max(75, float(analytics_snapshot.get('average_accuracy', 70)) + 3):.1f}.",
        ]
    )

    if not settings.openrouter_api_key:
        return fallback_summary, fallback_plan

    prompt = {
        "player": display_name,
        "profile": profile,
        "analytics": analytics_snapshot,
        "task": (
            "Write concise premium chess coaching feedback. Return strict JSON with keys "
            "'summary' and 'training_plan'. Training plan should have 4 numbered lines."
        ),
    }

    try:
        with httpx.Client(timeout=25.0) as client:
            response = client.post(
                f"{settings.openrouter_base_url}/chat/completions",
                headers={
                    "Authorization": f"Bearer {settings.openrouter_api_key}",
                    "Content-Type": "application/json",
                },
                json={
                    "model": settings.openrouter_model,
                    "messages": [
                        {"role": "system", "content": "You are a top chess performance coach."},
                        {"role": "user", "content": json.dumps(prompt)},
                    ],
                    "temperature": 0.4,
                    "response_format": {"type": "json_object"},
                },
            )
            response.raise_for_status()
            body = response.json()
            content = body["choices"][0]["message"]["content"]
            parsed = json.loads(content)
            return parsed.get("summary", fallback_summary), parsed.get("training_plan", fallback_plan)
    except Exception:
        return fallback_summary, fallback_plan

