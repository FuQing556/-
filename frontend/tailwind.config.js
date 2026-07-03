/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        primary: '#16a34a',     // 绿色-农业主题
        primaryDark: '#15803d',
        accent: '#f59e0b',      // 金色-警示
        danger: '#dc2626',      // 红色-病害
        bg: '#f0fdf4',          // 浅绿背景
      },
      fontFamily: {
        sans: ['"PingFang SC"', '"Microsoft YaHei"', '"Helvetica Neue"', 'sans-serif'],
      },
    },
  },
  plugins: [],
}
