# Mi Energía · Índice de Comportamiento Energético (ICE)

Propuesta para la **Hackatón Innóvate Grupo EPM 2026**. Convierte la lectura horaria del medidor inteligente en una nota de 0 a 100 (el ICE), en acciones para cada hogar y en un plan de EPM para mitigar El Niño.

**Plataforma:** https://yrestrepoa.github.io/mi-energia-ice-epm/

## Cómo se usa
Al entrar eliges un perfil: **Hogar**, **Empresa** o **EPM admin**. Es una demostración: no pide contraseñas ni datos reales.

| Perfil | Qué encuentra |
|---|---|
| 🏠 Hogar | **Mi hogar** (ICE, consumo y 3 productos del portafolio oficial en orden de prioridad, cada uno con su razón), **Mi factura** (factura digital, formas de pago, acuerdo en cuotas, recordatorios), **Mi casa 3D** (aparatos inferidos con NILM), **Pantalla del hogar** (semáforo y enchufes inteligentes), **Mi huella** (CO₂ y bosque del barrio) y **Metas y reto** (meta CREG 101 120, agua y reto de barrio). El **asistente** es una ventana flotante que responde con los datos del hogar, por texto o voz. |
| 🏭 Empresa | ICE empresarial, penalización por energía reactiva y oportunidades enlazadas a los servicios y canales reales de EPM. Datos sintéticos, señalados en pantalla. |
| 🛡️ EPM | Un recorrido de 4 pasos (Detectar en la Tabla ICE, Entender en la ficha del hogar, Actuar con una campaña, Medir en el simulador) sobre: gemelo digital de la demanda, ficha de cualquier cliente, simulador El Niño con escenarios, campañas por segmento, tabla ICE con pruebas de robustez y vista Grupo EPM. |

## Módulos del reto y dónde están
| Módulo | Notebook | Plataforma |
|---|---|---|
| Perfiles de consumo (K-Means) | Sección 3 | Tabla ICE, Mi hogar |
| Salud de pago (regresión logística) | Sección 4 | Ficha cliente, Mi factura |
| ICE 0-100 con subíndices | Secciones 6 y 6b | Mi hogar, Tabla ICE |
| Portafolio sugerido (3 productos del portafolio oficial) | Sección 7 | Mi hogar, Ficha cliente, asistente |
| Estrategia El Niño | Sección 8 | Simulador El Niño |
| NILM (opcional) | Sección 5 | Mi casa 3D |

## ICE
| Subíndice | Peso |
|---|---|
| Eficiencia (kWh frente a subsistencia) | 30% |
| Flexibilidad en hora punta (6 a 9 p. m.) | 25% |
| Salud de pago (1 − P(mora)) | 20% |
| Calidad de carga (reactiva y carga base nocturna) | 15% |
| Estabilidad y tendencia | 10% |

**Robustez:** si cada peso se mueve ±10%, el ranking se mantiene (Spearman 0,996) y solo 2,6% de los hogares cambia de segmento. El modelo de mora es un bosque aleatorio con AUC 0,72 (IC 95%: 0,63 a 0,79), validado por hogar y con 20 repeticiones. Supera por poco a la línea base del historial de pago (0,70); además del historial aportan el alza de la factura, los días de retraso y la energía reactiva.

## Portafolio por hogar
Cada hogar recibe 3 productos del portafolio oficial del reto (`portafolio.csv`), activados por reglas ligadas a su perfil y priorizados por ahorro. Si el riesgo de mora es alto, Energía prepago va primero.

| Código | Se recomienda cuando |
|---|---|
| PREPAGO | Riesgo de mora mayor a 45% o 2 o más facturas pendientes |
| EFICIENCIA | Señal de nevera o motor ineficiente, carga base alta, o consumo Medio o Extremo |
| EPM_A_TU_PUERTA | Señal de nevera o motor viejo, o picos de ducha eléctrica |
| SOLAR | Más de 150 kWh al mes, sin generación y 25% o más del consumo de día |
| SOLAR_BATERIAS | Ya inyecta energía, o consumo Extremo con más de 15% en la hora punta |
| SOLAR_COMUNITARIA | Más de 12% en la hora punta, o como opción sin instalar nada en casa |

`fichas_clientes.csv` trae para cada hogar el código, el nombre, el ahorro en kWh y pesos, y la razón de cada producto.

## Impacto ante El Niño
Sobre 1.000.000 de clientes residenciales:

| Escenario | Adopción | MW evitados en punta | GWh ahorrados en 6 meses |
|---|---|---|---|
| Conservador | 10% | 4,0 | 3,6 |
| Base | 25% | 19,8 | 17,9 |
| Optimista | 40% | 42,2 | 43,1 |

Los supuestos se editan en la sección 8 del notebook. Un piloto con grupo de control los convertiría en evidencia.

## Seguridad de la factura digital
El QR del contador solo identifica el contrato y permite pagar por referencia, sin mostrar datos. Para ver la cuenta se necesitan el código de un solo uso que viene dentro de la última factura de papel, los últimos 4 dígitos de la cédula del titular y un código enviado al celular registrado. Después se entra con huella o cara. Lo marcado como "Propuesta" en la plataforma no es un servicio actual de EPM.

## Accesibilidad
Cada pantalla tiene una explicación en lenguaje sencillo que se puede escuchar. Además: texto grande, alto contraste, modo simple, reducción de animaciones, navegación por teclado, etiquetas para lectores de pantalla y semáforo con formas y palabras, no solo color.

## Archivos
- `index.html`: la plataforma completa en un solo archivo estático, publicada con GitHub Pages.
- `notebook/ICE_EPM.ipynb`: ETL, variables, perfiles, salud de pago, ICE, robustez, NILM, portafolio y estrategia El Niño.
- `resultados/`: `tabla_ice.csv`, `fichas_clientes.csv` e `ice_data.json` (los usa la plataforma).
- `app/`: plantilla de la plataforma y `build.py` para regenerarla.

## Cómo reproducir
1. Copia los CSV del reto en `data/` (`consumos.csv`, `facturas.csv`, `cuentas.csv`, `dias_mora.csv`, `fecha_pago.csv`, `portafolio.csv`). No se versionan porque son datos reales de hogares.
2. `pip install -r requirements.txt`
3. Ejecuta `notebook/ICE_EPM.ipynb`.
4. `python app/build.py` regenera `index.html`.

> Prototipo de concepto para la Hackatón Innóvate Grupo EPM 2026. No es un servicio oficial de EPM. La marca, los colores y el logo de EPM se usan solo para la propuesta al reto.
