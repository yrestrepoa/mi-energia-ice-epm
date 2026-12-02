# Mi Energía · Índice de Comportamiento Energético (ICE)
Propuesta para la **Hackatón Innóvate Grupo EPM 2026**: inteligencia energética del hogar para mitigar el fenómeno de El Niño.

**Plataforma en línea:** https://yrestrepoa.github.io/mi-energia-ice-epm/

## La idea
Un mismo motor, el **ICE (0-100)**, calculado cada noche con la lectura horaria del medidor inteligente, que llega a los hogares por tres canales en fases:

| Fase | Canal | Para quién |
|---|---|---|
| 1 | 💬 Asistente por **WhatsApp**: ICE semanal, alerta de hora punta, factura con pago PSE y ofertas a la medida | Todos los hogares |
| 2 | 🚦 **Semáforo** LED junto a la nevera que cambia de color en hora punta | Hogares Críticos y En riesgo |
| 3 | 🏆 **Reto de barrio "Horas Verdes"**: puntos por % de mejora, canjeables por descuento | Activado durante El Niño |

## Perfiles
- **Cliente (hogar):** Mi hogar (ICE, portafolio, meta CREG 101 120), Mi factura (factura digital con activación segura, alternativas de pago, acuerdo en cuotas, recordatorios y puntos por pagar a tiempo), asistente que responde por texto y voz con sus datos reales, gemelo 3D de la casa con los aparatos inferidos por NILM, semáforo, Mi huella de CO₂ con el bosque del barrio, Mis metas y reto de barrio con los vecinos anonimizados.
- **Plataforma EPM:** gemelo digital, simulador "Botón El Niño" por intensidad, ficha de cualquier cliente, centro de campañas por segmento, vista El Niño y vista Grupo EPM.

- **Empresa:** ICE empresarial, penalización por energía reactiva, oportunidades priorizadas y respuesta de demanda (datos sintéticos, señalados en pantalla).

## Factura digital segura
El QR del contador solo identifica el contrato y permite pagar por referencia, sin mostrar datos. Para ver la cuenta se necesita: código de activación de un solo uso que viene dentro de la última factura de papel, últimos 4 dígitos de la cédula del titular y un código al celular registrado. Después se entra con huella o cara. Tres intentos fallidos bloquean la activación y se avisa al titular. Lo marcado como "Propuesta" en la app no es un servicio actual de EPM.

## Robustez (notebook, sección 6b)
- Sensibilidad de pesos: con cada peso movido ±10%, el ranking se mantiene (Spearman 0,99) y solo 3,7% de hogares cambia de segmento; con ±25%, Spearman 0,98.
- Modelo de mora: AUC 0,67 (IC 95% 0,58 a 0,75). Con 22 hogares no supera a la línea base del historial de pago (0,70); se recalibra con la base completa.
- Impacto El Niño en escenarios: conservador 4 MW, base 19,8 MW, optimista 42 MW.

## Accesibilidad
Explicación en lenguaje sencillo en cada pantalla con lectura en voz alta, texto grande, alto contraste, modo simple, reducir animaciones, navegación por teclado, enlace para saltar al contenido, etiquetas para lectores de pantalla y semáforo con formas y palabras (no solo color).

## Contenido
- `index.html`: plataforma interactiva con el gemelo digital energético, WhatsApp, semáforo, ficha del hogar, reto de barrio, vista EPM ante El Niño y vista transversal del Grupo EPM (energía, agua y gas). Es un solo archivo estático: ábrelo en el navegador o despliégalo en Vercel o Netlify.
- `notebook/ICE_EPM.ipynb`: ETL → variables → perfiles (K-Means) → salud de pago (regresión logística) → ICE → señales NILM → portafolio → estrategia ante El Niño.
- `resultados/`: `tabla_ice.csv`, `fichas_clientes.csv` e `ice_data.json` (los usa el demo).
- `app/`: plantilla del demo y `build.py` para regenerarlo.

## Cómo reproducir
1. Copia los CSV del reto en `data/` (`consumos.csv`, `facturas.csv`, `cuentas.csv`, `dias_mora.csv`, `fecha_pago.csv`). No se versionan.
2. `pip install -r requirements.txt`
3. Ejecuta `notebook/ICE_EPM.ipynb`.
4. `python app/build.py` para actualizar el demo.

## ICE
| Subíndice | Peso |
|---|---|
| Eficiencia (kWh frente a subsistencia) | 30% |
| Flexibilidad en hora punta (6-9 p. m.) | 25% |
| Salud de pago (1 − P(mora)) | 20% |
| Calidad de carga (reactiva y carga base nocturna) | 15% |
| Estabilidad y tendencia | 10% |

## Impacto estimado ante El Niño
Con 25% de adopción sobre 1.000.000 de clientes residenciales: **19,8 MW** evitados en punta, **17,9 GWh** ahorrados en 6 meses y **2.260 t de CO₂** evitadas. Los supuestos son editables en la sección 8 del notebook.

> Prototipo de concepto para la Hackatón Innóvate Grupo EPM 2026. No es un servicio oficial de EPM. Marca, colores y logo de EPM usados solo para la propuesta al reto.
