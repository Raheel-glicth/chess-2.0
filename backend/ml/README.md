# ML and LLM Integration

## ML Model (Weakness Classifier)

Training entrypoint:
- [train_weakness_model.py](C:\Users\harman deep singh\chatchesss\backend\ml\train_weakness_model.py)

Training dataset:
- [weakness_training_sample.csv](C:\Users\harman deep singh\chatchesss\backend\ml\data\weakness_training_sample.csv)

Output artifact:
- `backend/ml/artifacts/weakness_bundle.joblib`

Run training:

```powershell
cd backend
python ml/train_weakness_model.py
```

Custom dataset/output:

```powershell
cd backend
python ml/train_weakness_model.py --dataset ml/data/weakness_training_sample.csv --output ml/artifacts/weakness_bundle.joblib --clusters 3
```

Runtime loading:
- [weakness_service.py](C:\Users\harman deep singh\chatchesss\backend\app\services\weakness_service.py) loads `WEAKNESS_MODEL_PATH`.
- If no artifact exists, fallback model is used.

## LLM Integration (Coaching)

Inference service:
- [coaching_service.py](C:\Users\harman deep singh\chatchesss\backend\app\services\coaching_service.py)

Route:
- `POST /api/v1/insights/{user_id}/refresh`

Environment:
- `OPENROUTER_API_KEY`
- `OPENROUTER_MODEL`
- `OPENROUTER_BASE_URL`

