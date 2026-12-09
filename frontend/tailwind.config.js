export default {
  content: ["./index.html", "./src/**/*.{js,jsx}"],
  darkMode: "media",
  theme: { extend: { colors: { brand: { 50: "#eef4ff", 500: "#2f6bff", 600: "#1f55e0", 700: "#1a45b8", 900: "#10264f" } },
    keyframes: { pop: { "0%": { transform: "scale(.96)", opacity: 0 }, "100%": { transform: "scale(1)", opacity: 1 } } },
    animation: { pop: "pop .15s ease-out" } } },
};
