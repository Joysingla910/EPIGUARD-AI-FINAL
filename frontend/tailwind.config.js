/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{js,jsx}"],
  theme: {
    extend: {
      colors: {
        ink: "#0B1220",
        panel: "#111A2B",
        line: "#1E2A3F",
        vital: "#3ED6B5",
        alertHigh: "#FF5D5D",
        alertMed: "#FFB454",
        muted: "#6C7A93",
      },
      fontFamily: {
        mono: ["'JetBrains Mono'", "ui-monospace", "monospace"],
        sans: ["'Inter'", "ui-sans-serif", "system-ui"],
      },
    },
  },
  plugins: [],
}
