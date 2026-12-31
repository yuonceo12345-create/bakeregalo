# Animales del Perú / Animals of Peru: encargo vigente

Libro para colorear bilingüe para Amazon KDP, **de 8 años a adultos**. Reemplaza al encargo
anterior (estilo simple, 4 a 8 años); `prueba/` y `originales/` son de esa primera versión.
Las imágenes se generan **localmente, con la tarjeta gráfica de la laptop del usuario**.

## Pasos
1. **Laptop.** Detectar GPU, VRAM, RAM y espacio libre. Decir si alcanza para ComfyUI con
   Z-Image Turbo (completa, FP8 o GGUF); si no, proponer otro modelo con licencia comercial.
   Verificar licencias, decir cuánto se descarga y **esperar el OK antes de instalar**.
2. **Estilo (nada simple).** Line art en blanco y negro, sin grises, líneas cerradas. Escena rica:
   animal protagonista con textura, paisaje peruano real de su hábitat, plantas, fondo en capas y
   marco con diseños inspirados en textiles andinos. Zonas coloreables, sin manchas negras ni
   detalles diminutos.
3. **Prueba.** Alpaca, cóndor andino y oso de anteojos, 3 variantes de cada uno. Mostrarlas y
   **esperar la elección del usuario**.
4. **Libro, 30 páginas.** alpaca, llama, vicuña, guanaco, cóndor andino, vizcacha, taruca, puma,
   zorro andino, flamenco andino, gallito de las rocas, jaguar, oso de anteojos, guacamayo, tucán,
   delfín rosado, nutria gigante, perezoso, mono choro de cola amarilla, anaconda, paiche, caimán
   negro, rana venenosa, colibrí cola de espátula, pingüino de Humboldt, lobo marino, piquero
   peruano, pelícano, tortuga verde, perro sin pelo.
   8.5 x 11 in a 300 DPI (ampliar o vectorizar), márgenes según reglas vigentes de KDP, reverso en
   blanco, portadilla, portada a color con lomo. Nombres en español e inglés escritos con código.
5. **Control.** Anatomía, parecido con la especie, líneas cortadas, grises y ortografía. Regenerar
   las malas y dar la lista. Recordar declarar en KDP que las imágenes son de IA.

## Licencias y tamaños (consultados el 31/12/2026 en Hugging Face y GitHub)
| Pieza | Licencia | Tamaño |
|---|---|---|
| ComfyUI (Comfy-Org/ComfyUI) | GPL-3.0 (el programa) | sin dato oficial |
| ComfyUI-GGUF (city96), solo para GGUF | Apache-2.0 | pequeño |
| Tongyi-MAI/Z-Image-Turbo, completo | Apache-2.0 | unos 12.3 GB (fuente secundaria) |
| drbaph/Z-Image-Turbo-FP8 | Apache-2.0 | 6.15 GB |
| leejet/Z-Image-Turbo-GGUF | Apache-2.0 | Q3 3.14, Q4 3.86, Q5 4.54, Q6 5.26, Q8 6.58 GB |
| unsloth/Qwen3-4B-GGUF (codificador de texto) | Apache-2.0 | Q4 2.50, Q8 4.28, BF16 8.05 GB |
| VAE del repositorio Z-Image-Turbo | Apache-2.0 | 0.17 GB |
| Alternativa: black-forest-labs/FLUX.2-klein-4B | Apache-2.0 | 7.75 GB + codificador 8.05 GB |

## Lo aprendido en la primera prueba
- «spectacled / eyeglasses» le pone gafas reales al oso: describir manchas de pelaje.
- «rooster-like comb» convierte al cóndor en gallo. Solo el macho tiene cresta; con «low smooth
  fleshy ridge» salió sin cresta (hembra).
- Los fondos quedan cortados en los bordes: un marco los cierra. Conviene hacerlo con código.
- `scripts/pagina.py` limpia, vectoriza (VTracer 1.1) y escribe los nombres con la fuente incrustada.
  Elimina trazos de menos de 45 px a escala 3x: revisar ese valor para escenas con más textura.
- KDP, 24 a 150 páginas: margen interior >= 0.375 in, exterior >= 0.25 in sin sangrado y >= 0.375 in
  con sangrado; lomo = páginas x 0.002252 in (papel blanco, b/n); texto en lomo solo con más de 79.
  Volver a comprobar antes de maquetar.
