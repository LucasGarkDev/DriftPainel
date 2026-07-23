/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{ts,tsx}', './tests/**/*.{ts,tsx}'],
  theme: {
    extend: {
      colors: {
        ink: '#17202A',
        steel: '#496173',
        mint: '#2EA98C',
        amber: '#D9902F',
        coral: '#D95D50'
      }
    }
  },
  plugins: []
};
