/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,jsx}",
  ],
  theme: {
    extend: {
      colors: {
        'hcc': '#d62728',
        'traditional': '#2ca02c',
        'nordic': '#1f77b4',
        'strain': '#ff7f0e',
        'ideal': '#9467bd',
      }
    },
  },
  plugins: [],
}
