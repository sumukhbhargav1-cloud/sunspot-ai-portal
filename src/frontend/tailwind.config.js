/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        'sunspot-black': '#000000',
        'sunspot-yellow': '#FFD400',
        'sunspot-white': '#FFFFFF',
      },
      backgroundColor: {
        'primary': 'var(--color-bg)',
        'accent': 'var(--color-accent)',
      },
      textColor: {
        'primary': 'var(--color-foreground)',
        'accent': 'var(--color-accent)',
      },
    },
  },
  plugins: [],
}