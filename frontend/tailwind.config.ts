import type { Config } from "tailwindcss";

const config: Config = {
  content: [
    "./app/**/*.{js,ts,jsx,tsx,mdx}",
    "./components/**/*.{js,ts,jsx,tsx,mdx}",
    "./lib/**/*.{js,ts,jsx,tsx,mdx}"
  ],
  theme: {
    extend: {
      colors: {
        ink: "#080706",
        walnut: "#2c1f16",
        mahogany: "#4f3020",
        parchment: "#f3ebd4",
        gold: "#bf9455"
      },
      boxShadow: {
        velvet: "0 14px 35px rgba(0,0,0,0.45)"
      }
    }
  },
  plugins: []
};

export default config;

