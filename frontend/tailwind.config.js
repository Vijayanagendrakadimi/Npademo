/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        'npa-blue': '#003366',
        'npa-green': '#009933',
      }
    },
  },
  plugins: [],
}
