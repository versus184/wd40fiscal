import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  base: '/wd40fiscal/',
  build: {
    outDir: 'dist',
    assetsDir: 'assets',
  },
})
