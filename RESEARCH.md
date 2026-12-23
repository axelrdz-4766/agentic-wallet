# ¿Cuánto esfuerzo debería costarte elegir?

[Volver a Agentic Wallet](README.md) · [Experimento propuesto](#experimento) · [Referencias](#referencias)

En una librería puedes decir «a mi mamá le encanta resolver misterios» y dejar que el librero te haga una buena pregunta. Frente a un buscador, te toca traducir esa misma idea a palabras clave, géneros y filtros.

En México, el comercio electrónico de bienes y servicios representó el **6.9 % del PIB en 2024**. Su valor agregado alcanzó 2.31 billones de pesos a precios corrientes y creció **7.1 % en términos reales** frente a 2023, según el [INEGI](https://www.inegi.org.mx/contenidos/saladeprensa/boletines/2026/vabcoel/vabcoel2024_CP.pdf). ¿Cuánto del trabajo de buscar y comparar podemos delegar?

## ¿Por qué tres?

La primera versión mostraba tres mouses porque eran todo el catálogo. Cuando llegamos a 30 productos, mantuvimos hasta tres por turno. Puedes recorrer los diez artículos de cada categoría diciendo «enséñame otros tres» o cambiar el criterio a mitad de la búsqueda con «mejor uno que podamos leer juntos».

**Nuestra hipótesis, pendiente de validación.** Si aún no sabes exactamente qué quieres, comparar tres opciones por turno en lugar de cinco podría requerir menos esfuerzo mental y ayudarte a elegir algo que se ajuste igual de bien a tus preferencias. En ambos casos, el agente explica su recomendación y puedes pedir más opciones.

## Qué encontramos en la literatura y qué decidimos construir

| Pregunta | Qué encontraron otros investigadores | Nuestra decisión de diseño |
| --- | --- | --- |
| ¿Más opciones siempre dificultan elegir? | [Scheibehenne, Greifeneder y Todd (2010)](https://doi.org/10.1086/651235) analizaron 50 experimentos con 5,036 participantes. El efecto promedio fue casi nulo, con diferencias importantes entre estudios. | Mostrar una selección inicial y conservar el acceso al resto del catálogo. |
| ¿Cuándo pesa más la elección? | [Chernev, Böckenholt y Goodman (2015)](https://chernev.com/wp-content/uploads/2017/02/ChoiceOverload_JCP_2015.pdf) reunieron 99 observaciones de 7,202 participantes. Importaban la complejidad de las opciones, la dificultad de la tarea, la incertidumbre sobre las preferencias y el objetivo de la persona. | Usar las preferencias que el comprador ya expresó y aclarar las ambigüedades antes de crear un pedido. |
| ¿Puede ayudar un agente? | En una tienda simulada, [Häubl y Trifts (2000)](https://doi.org/10.1287/mksc.19.1.4.15178) observaron que una herramienta de recomendación redujo el esfuerzo de búsqueda y mejoró la calidad de las decisiones. | Filtrar primero y explicar después qué característica hace que una opción encaje mejor. |
| ¿Qué cambia al llenar la pantalla? | [Im, Ju y Johnson (2021)](https://doi.org/10.1108/JRIM-10-2020-0213) estudiaron la navegación con seguimiento ocular (90 participantes) y un segundo experimento en línea (121 participantes). La complejidad de la página influyó en la valoración de sus elementos. La atención al producto principal se mantuvo estable. | Destacar la diferencia entre productos en cada tarjeta y dejar las especificaciones para quien abra la ficha. |

Revisamos estos trabajos después de construir el prototipo. Ninguno establece que tres sea el número óptimo ni evalúa Agentic Wallet. Además, decidimos separar dos permisos. Puedes dejar que el agente prepare el pedido y conservar en tu banco la decisión de pagar.

<a name="experimento"></a>

## Cómo sabremos si conviene mostrar tres opciones

**Estudio propuesto · Sin resultados todavía.** Las [pruebas técnicas del MCP local](README.md#pruebas) comprueban el funcionamiento del software. Para medir lo que cuesta elegir necesitamos observar a personas tomando decisiones.

Imagina que buscas un teclado para jugar en un escritorio pequeño, quieres conservar las flechas y prefieres evitar cables. Podrías decidir en diez segundos y descubrir después que el teclado necesita un cable. Por eso mediremos tanto el esfuerzo como el cumplimiento de tus requisitos.

| Grupo | Qué verá cada participante |
| --- | --- |
| A · Catálogo | Una cuadrícula con los 30 productos y filtros por categoría. |
| B · Agente con tres opciones | Hasta tres opciones por turno, con la posibilidad de pedir más. |
| C · Agente con cinco opciones | La misma experiencia del grupo B, con hasta cinco opciones por turno. |

**La comparación principal será entre B y C para quienes aún estén explorando.** Así podremos estudiar el tamaño de cada tanda. Comparar A con B o C nos dirá cómo se comportan las experiencias completas, donde también cambian la interfaz y la ayuda del agente.

### Protocolo propuesto y criterios para revisar la hipótesis

1. **Antes de reclutar**, fijaremos cómo identificar a quienes aún están explorando, el tamaño de la muestra, la diferencia mínima relevante en esfuerzo y el margen aceptable de pérdida de ajuste.
2. **Asignaremos al azar** a cada persona a un grupo. Cada persona indicará sus prioridades y cuánto sabe ya sobre lo que busca antes de ver el catálogo. Equilibraremos las tareas de libros, teclados y mouses. Todos tendrán el mismo inventario, precios, atributos y posibilidad de abandonar sin comprar. El ensayo será simulado, sin teléfonos ni pagos.
3. **Entre B y C** mantendremos el mismo modelo, instrucciones, orden de relevancia y criterio de recomendación. Solo variará el número de opciones por turno. Registraremos qué productos se mostraron y en qué orden.
4. **Medida principal.** Al elegir o abandonar, cada persona calificará el esfuerzo mental de 1 a 7. Mediremos también qué proporción de las prioridades declaradas cumple el producto elegido. Mediremos el tiempo hasta elegir o abandonar, el número de interacciones, la tasa de abandono, la satisfacción y la confianza.
5. **Decisión.** Estimaremos las diferencias entre grupos con intervalos de confianza del 95 %. Solo consideraremos respaldada la hipótesis si tres reduce el esfuerzo en una magnitud relevante y conserva el ajuste dentro del margen previsto. Revisaremos también si aumentan los abandonos. Si la evidencia resulta insuficiente, lo diremos.

Si cinco opciones funcionan mejor para quienes saben exactamente qué buscan, probaríamos una selección que se adapte a esa certeza. Si una persona ya pidió un modelo concreto, ¿para qué obligarla a comparar?

## Referencias

1. Häubl, G. y Trifts, V. (2000). [Consumer Decision Making in Online Shopping Environments: The Effects of Interactive Decision Aids](https://doi.org/10.1287/mksc.19.1.4.15178). *Marketing Science*, 19(1), 4–21.
2. Scheibehenne, B., Greifeneder, R. y Todd, P. M. (2010). [Can There Ever Be Too Many Options? A Meta-Analytic Review of Choice Overload](https://doi.org/10.1086/651235). *Journal of Consumer Research*, 37(3), 409–425.
3. Chernev, A., Böckenholt, U. y Goodman, J. (2015). [Choice Overload: A Conceptual Review and Meta-Analysis](https://doi.org/10.1016/j.jcps.2014.08.002). *Journal of Consumer Psychology*, 25(2), 333–358. [Texto completo en PDF](https://chernev.com/wp-content/uploads/2017/02/ChoiceOverload_JCP_2015.pdf).
4. Im, H., Ju, H. W. y Johnson, K. K. P. (2021). [Beyond Visual Clutter: The Interplay Among Products, Advertisements, and the Overall Webpage](https://doi.org/10.1108/JRIM-10-2020-0213). *Journal of Research in Interactive Marketing*, 15(4), 804–821.
5. INEGI (18 de febrero de 2026). [Valor Agregado Bruto del Comercio Electrónico 2024](https://www.inegi.org.mx/contenidos/saladeprensa/boletines/2026/vabcoel/vabcoel2024_CP.pdf). Comunicado de prensa 9/26. Resultados preliminares.
