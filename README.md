<a name="inicio"></a>

![Agentic Wallet. Una burbuja de conversación toma la forma de una bolsa de compra con una marca de aprobación.](assets/agentic-wallet.png)

# ¿Y si la próxima generación de tiendas no tuviera página web?

**Agentic Wallet · Agentic Commerce**<br>
Un servidor MCP para elegir, reservar y consultar un pedido desde tu agente de IA.

Antes, para comprar un libro, caminabas hasta la librería. Con las .com, escribías su dirección en el navegador. Después llegaron las apps y la librería te cabía en el bolsillo. Pero ¿qué seguirá después?

**¿Qué app abres cuando todavía no sabes que el regalo perfecto es un libro?**

> «Vega, quiero regalarle algo a mi mamá. Últimamente casi no nos vemos».

Tu agente recuerda que a ella le encanta adivinar al culpable a media película. Consulta el catálogo de una librería y te propone un libro de misterios para resolver juntos, uno cada domingo.

Hasta ahora, tú ibas a la tienda. **¿Y si la tienda llegara a tu conversación?**

El agente usa el contexto de la conversación para buscar y recomendar. La tienda comprueba el precio, el inventario y el presupuesto. **Tú decides si se completa la compra.**

Esta edición funciona en tu equipo con un banco simulado. Puedes recorrer los 30 productos, cambiar el catálogo y ejecutar las pruebas sin registrar una cuenta. El prototipo que probamos con CoDi se documenta por separado.

**[Instalar el MCP](#instalacion)** · **[Ver el pago real](#pago-real)** · **[Leer la investigación](RESEARCH.md)**

## Tu agente compara. Tú eliges. Tú autorizas.

La tienda ofrece libros, teclados y mouses. Tu agente te muestra hasta tres opciones por turno. Puedes pedirle otras, ampliar una ficha o detenerte sin comprar.

> «A mi mamá le encantan los misterios. ¿Qué libro podríamos leer juntos los domingos?»

![Una selección de libros con La casa del último tren, Un caso cada domingo y El atlas de los enigmas.](assets/libros.png)

*Un caso cada domingo*, el libro del corto, también está en el catálogo. Tiene 52 misterios para resolver en compañía.

<details>
<summary><strong>Otro ejemplo · Un teclado para un escritorio pequeño</strong></summary>

> «Busco un teclado para jugar. Tengo poco espacio y quiero conservar las flechas».

![Tres teclados con formatos de 60, 65 y 75 por ciento.](assets/teclados.png)

El Pulso Arcade 65 conserva las flechas en un formato compacto. Para quien prefiere escribir en silencio, el Nube Mini 60 ocupa aún menos espacio.

</details>

<details>
<summary><strong>Otro ejemplo · Un mouse para jugar sin cables</strong></summary>

> **Tú** · Quiero un mouse para jugar. Ya tengo demasiados cables en el escritorio.

![Galería local. El Logitech G305 es inalámbrico. El Razer DeathAdder V3 y el HyperX Pulsefire Haste 2 usan cable.](assets/catalogo.png)

*Ejemplo con tres de los diez mouses del catálogo.*

> **Agente** · Elegiría el Logitech G305. Es el único inalámbrico de los tres.
>
> **Tú** · Va, compra el primero.

</details>

Cuando dices **«compra el segundo»**, el agente conserva la oferta que viste en esa posición. La tienda reserva una unidad durante diez minutos y devuelve un folio. Tú decides en la terminal y vuelves al chat.

> **Tú** · ¿Quedó?

El agente recupera el **mismo folio**, el estado del pedido y el saldo disponible.

<a name="instalacion"></a>

## Instalar el MCP

Necesitas [uv](https://docs.astral.sh/uv/getting-started/installation/), Python 3.12 o posterior y un cliente MCP que pueda iniciar procesos locales por `stdio`. La primera instalación descarga las dependencias. Si tu cliente solo acepta una URL, esta edición local requiere otro cliente.

```sh
git clone https://github.com/axelrdz-4766/agentic-wallet.git
cd agentic-wallet
uv sync --locked
```

### Con Codex CLI

Desde la carpeta del proyecto, registra el servidor una vez. Si ya tienes una entrada llamada `agentic-wallet`, comprueba primero su ruta con `codex mcp get agentic-wallet` para evitar reemplazarla. Estos comandos usan Bash o Zsh.

```sh
codex mcp add agentic-wallet -- uv --directory "$PWD" run --locked python -m wallet
codex mcp get agentic-wallet
```

Comprueba que el transporte sea `stdio` y que la ruta corresponda al clon local. Abre una sesión nueva de Codex.

<details>
<summary><strong>Con otros clientes locales · Configuración JSON</strong></summary>

Si tu cliente usa `mcpServers`, añade esta entrada sin borrar las demás. Sustituye la ruta por la carpeta absoluta que contiene `pyproject.toml`. En Windows puedes usar una ruta como `C:/Users/Axel/agentic-wallet`.

```json
{
  "mcpServers": {
    "agentic-wallet": {
      "command": "uv",
      "args": ["--directory", "/ruta/agentic-wallet", "run", "--locked", "python", "-m", "wallet"]
    }
  }
}
```

Reinicia el cliente. Si no encuentra `uv`, usa la ruta completa del ejecutable en `command`. Los clientes compatibles con MCP Apps pueden mostrar la galería. Los demás reciben las mismas ofertas en texto.

</details>

### Haz tu primer pedido

1. **En el chat**, escribe «Usa Agentic Wallet y muéstrame los primeros tres libros del catálogo en orden. Si no tienes acceso, dime “Sin conectar”». En el catálogo inicial verás *Un caso cada domingo* en segundo lugar.
2. Pide «Compra el segundo». El estado debe ser `pendiente`. Copia el folio.
3. **En tu terminal**, desde la carpeta del proyecto, elige una de las dos acciones. Sustituye el folio de ejemplo por el tuyo.

   ```sh
   uv run --locked python -m wallet --aprobar-demo OCT-1234567
   ```

   Para rechazar la reserva, usa este comando en lugar del anterior.

   ```sh
   uv run --locked python -m wallet --rechazar-demo OCT-1234567
   ```

4. **De vuelta en el chat**, pregunta «¿Quedó mi pedido? ¿Cuánto me queda?». Si aprobaste tu primera compra de $0.01 MXN, el mismo folio debe aparecer como `pagado` con $999.99 MXN disponibles. Si rechazas o dejas vencer la reserva, recuperas el centavo.

Todos los importes son simulados. El presupuesto inicial es de $1,000 MXN y el límite por compra es de $200 MXN. La tienda no mueve dinero ni envía productos.

## Cómo funciona

| Herramienta | Qué hace |
| --- | --- |
| `buscar_productos` | Filtra por categoría, ordena por afinidad y devuelve hasta tres ofertas por página. También abre una ficha por identificador. |
| `ver_presupuesto` | Desglosa el gasto, las reservas y el saldo en centavos de MXN. |
| `solicitar_compra` | Reserva una unidad. Repetir la solicitud con los mismos identificadores y total recupera el folio. |
| `consultar_pedido` | Devuelve el estado del pedido y el presupuesto actualizado. |

La decisión se toma fuera de las herramientas MCP. La terminal permite ensayar ese paso, pero cualquier proceso con los permisos de tu usuario podría simularlo. Usa esta versión para desarrollo local con una sola persona por base de datos.

<details>
<summary><strong>Adaptar la tienda a tu catálogo</strong></summary>

Copia [el catálogo JSON](wallet/catalog.json) y define `AGENTIC_WALLET_CATALOG` con la ruta absoluta de tu copia. Cada clave identifica una oferta. Asigna otra clave al sustituir un producto. El [esquema](wallet/catalog.py) valida categorías, precios e inventario. El total incluye envío.

[La tienda](wallet/store.py) guarda pedidos en `~/.agentic-wallet/demo.sqlite3`. Define `AGENTIC_WALLET_HOME` con una carpeta nueva para aislar un ensayo. Usa las mismas variables en el cliente y en la terminal. Reinicia el servidor tras editar el catálogo.

</details>

## Pruebas

Desde la raíz del proyecto, ejecuta la suite de Python. La prueba del puente visual también requiere Node.js.

```sh
uv run --locked pytest -q
uv run --locked ruff check wallet tests
uv run --locked ruff format --check wallet tests
node --test tests/catalog_bridge.mjs
```

[La prueba MCP](tests/test_reference_stdio.py) inicia el servidor, reserva la segunda oferta, repite la solicitud y comprueba el folio después de aprobar y reiniciar. [Las pruebas de la tienda](tests/test_store.py) cubren inventario concurrente, cambios de precio, límites, rechazos y vencimientos.

## ¿Y si el problema de comprar fuera tener que elegir?

Una búsqueda de «libros de misterio» puede devolver miles de títulos. ¿Cuántos tendrías que comparar para encontrar uno que tú y tu mamá quieran leer juntos?

En Agentic Wallet, el agente usa lo que ya le contaste para recomendarte hasta tres opciones y explicarte por qué podrían gustarte. Tú decides si quieres seguir explorando.

> «Ninguno me convence. Enséñame otros tres».

### ¿Qué sabemos sobre el esfuerzo de elegir?

| Investigación | Hallazgo |
| --- | --- |
| [Scheibehenne, Greifeneder y Todd (2010)](https://doi.org/10.1086/651235) | En 50 experimentos con 5,036 participantes, el efecto promedio de la sobrecarga de elección fue casi nulo. Los resultados variaron mucho entre estudios. |
| [Chernev, Böckenholt y Goodman (2015)](https://chernev.com/wp-content/uploads/2017/02/ChoiceOverload_JCP_2015.pdf) | En 99 observaciones con 7,202 participantes, la complejidad de las opciones y la incertidumbre sobre las propias preferencias influyeron en cuándo resultaba difícil elegir. |
| [Häubl y Trifts (2000)](https://doi.org/10.1287/mksc.19.1.4.15178) | En una tienda simulada, una herramienta de recomendación redujo el esfuerzo de búsqueda y mejoró la calidad de las decisiones. |

### Nuestra hipótesis

Empezamos con tres opciones porque el catálogo entero cabía en tres tarjetas. Cuando llegamos a 30 productos, conservamos ese límite por turno. Después revisamos estos estudios. Ninguno establece que tres sea el número óptimo.

**Creemos que, si todavía estás explorando, comparar tres opciones por turno en vez de cinco podría requerir menos esfuerzo mental y ayudarte a elegir un producto que se ajuste igual de bien a tus preferencias.**

Falta comprobarlo con compradores. [Consulta el experimento propuesto y las referencias completas](RESEARCH.md).

## 52 domingos

*52 domingos* imagina cómo sería comprar en una librería por chat. El pago del corto es simulado.

[![52 domingos, corto completo sin sonido. Selecciona la imagen para escucharlo en YouTube.](assets/corto/52-domingos.webp)](https://youtu.be/-y5WBydgbUk)

**[▶ Ver con sonido en YouTube · 1 min 39 s](https://youtu.be/-y5WBydgbUk)** · [Subtítulos en español](assets/corto/52-domingos.es.srt)

<a name="pago-real"></a>
<a name="un-centavo-un-solo-gasto"></a>

## El futuro ya ocurrió. Costó un centavo.

[![Demostración técnica. El pedido pasa de pendiente a pagado y el servidor conserva el mismo folio.](assets/prueba/codi.webp)](https://youtu.be/HsCpH1Hl_gs)

**[▶ Ver la demostración técnica en YouTube · 59 s · sin audio](https://youtu.be/HsCpH1Hl_gs)**

**Prueba del prototipo con integración bancaria.** El servidor local de este repositorio simula la aprobación. En la prueba real, el comprador autorizó $0.01 MXN en Banorte por el Logitech G305. El dinero se envió a la cuenta de prueba de Pey. La referencia **9438870** del comprobante coincide con el pedido **OCT-9438870**, que pasó de pendiente a pagado en el mismo chat.

El video muestra primero la galería del prototipo en simulación. Luego sigue una sola operación a través de las capturas de ChatGPT, el comprobante de Banorte y una consulta posterior al servidor. La autorización bancaria ocurrió fuera de cámara.

<details>
<summary><strong>Seguir el folio en las capturas originales de ChatGPT</strong></summary>

![El chat muestra un solo aviso CoDi por $0.01 MXN y el folio OCT-9438870 pendiente.](assets/prueba/pendiente.jpg)

Tras la autorización, la tienda verificó la notificación firmada de Pey. Preguntamos «¿Quedó?» en la misma conversación.

![El chat recupera el mismo Logitech y el folio OCT-9438870 pagado, con $0.01 gastados, $0.00 reservados y $999.99 disponibles.](assets/prueba/pagado.jpg)

**Registro del chat · 32 s sin audio**

![Registro del chat en cuatro momentos. El comprador compara, consulta su límite, pide el Logitech y recupera el mismo folio pagado.](assets/prueba/compra.webp)

Estas capturas del prototipo inicial muestran los precios de esa versión. La aprobación bancaria ocurrió fuera del chat.

</details>

| Momento | Reservado | Gastado | Disponible |
| --- | ---: | ---: | ---: |
| Inicio | $0.00 | $0.00 | $1,000.00 |
| Aviso pendiente | $0.01 | $0.00 | $999.99 |
| Pago confirmado | $0.00 | $0.01 | $999.99 |

Todos los importes están en MXN. **El disponible es idéntico antes y después del pago.** La reserva ya había descontado el centavo. Por eso consultamos el estado del pedido. Tras reiniciar el servidor, persistieron un recibo y un gasto.

<details>
<summary><strong>Cómo se confirmó el pago del prototipo</strong></summary>

![El agente prepara la orden, el comprador autoriza en su banco y la tienda verifica la notificación de Pey.](assets/recorrido.svg)

La tienda reservó el importe antes de solicitar la notificación CoDi. Tras recibir el evento firmado de Pey, comprobó la operación y el monto. El adaptador bancario y el servicio alojado quedan fuera de esta distribución.

</details>

Para ver los videos sin conexión, abre [Agentic-Wallet.html](Agentic-Wallet.html) en tu navegador desde el clon local. Conserva la carpeta `assets` junto al archivo.

## Licencia

El código del MCP de referencia y sus pruebas se distribuyen bajo [Apache 2.0](LICENSE). Puedes usarlos, modificarlos y distribuirlos en proyectos comerciales conforme a la licencia. Las dependencias conservan sus propias licencias. Las marcas y los materiales audiovisuales de `assets/` quedan fuera de la licencia del código.

## Una conexión, muchas tiendas

Hoy conectamos una tienda. Imagina que mañana pudieras decir «Vega, ponme el paquete de siempre» o «Encuéntrame unos audífonos por menos de mil pesos que lleguen el viernes».

Tu agente ya conoce tus preferencias y tu presupuesto. **¿Por qué tendrías que presentarte de nuevo en cada tienda?**

### Referencias científicas

<details>
<summary><strong>Consultar las cinco fuentes bibliográficas y publicaciones originales</strong></summary>

1. Häubl, G. y Trifts, V. (2000). [Consumer Decision Making in Online Shopping Environments: The Effects of Interactive Decision Aids](https://doi.org/10.1287/mksc.19.1.4.15178). *Marketing Science*, 19(1), 4–21.
2. Scheibehenne, B., Greifeneder, R. y Todd, P. M. (2010). [Can There Ever Be Too Many Options? A Meta-Analytic Review of Choice Overload](https://doi.org/10.1086/651235). *Journal of Consumer Research*, 37(3), 409–425.
3. Chernev, A., Böckenholt, U. y Goodman, J. (2015). [Choice Overload: A Conceptual Review and Meta-Analysis](https://doi.org/10.1016/j.jcps.2014.08.002). *Journal of Consumer Psychology*, 25(2), 333–358. [Texto completo en PDF](https://chernev.com/wp-content/uploads/2017/02/ChoiceOverload_JCP_2015.pdf).
4. Im, H., Ju, H. W. y Johnson, K. K. P. (2021). [Beyond Visual Clutter: The Interplay Among Products, Advertisements, and the Overall Webpage](https://doi.org/10.1108/JRIM-10-2020-0213). *Journal of Research in Interactive Marketing*, 15(4), 804–821.
5. INEGI (18 de febrero de 2026). [Valor Agregado Bruto del Comercio Electrónico 2024](https://www.inegi.org.mx/contenidos/saladeprensa/boletines/2026/vabcoel/vabcoel2024_CP.pdf). Comunicado de prensa 9/26. Resultados preliminares.

</details>

> **Durante décadas, optimizamos las tiendas para que las personas encontraran productos.**
>
> **Quizá sea momento de optimizar los productos para que los agentes encuentren lo que las personas necesitan.**
