import { defineConfig } from 'vite';
import { svelte } from '@sveltejs/vite-plugin-svelte';

export default defineConfig({
  plugins: [
    svelte({
      compilerOptions: { customElement: true },
    }),
  ],
  build: {
    lib: {
      entry: 'src/main.js',
      formats: ['es'],
      fileName: () => 'chem-widgets.js',
    },
    outDir: 'dist',
    emptyOutDir: true,
  },
});
