/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    './src/pages/**/*.{js,ts,jsx,tsx,mdx}',
    './src/components/**/*.{js,ts,jsx,tsx,mdx}',
    './src/app/**/*.{js,ts,jsx,tsx,mdx}',
  ],
  theme: {
    extend: {
      colors: {
        'cyber-dark': '#0a0e27',
        'cyber-blue': '#00d4ff',
        'cyber-purple': '#7c3aed',
        'cyber-green': '#10b981',
        'cyber-red': '#ef4444',
        'cyber-gray': '#1e293b',
      },
    },
  },
  plugins: [],
}

