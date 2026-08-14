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
    rollupOptions: {
      output: {
        // Lazy-loaded library chunks (e.g. 3Dmol.js) land beside the bundle;
        // postbuild copies the whole dist/ tree so relative imports resolve.
        chunkFileNames: 'chem-chunks/[name]-[hash].js',
      },
    },
    outDir: 'dist',
    emptyOutDir: true,
  },
});
