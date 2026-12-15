<a name="inicio"></a>

![Agentic Wallet. Una burbuja de conversación toma la forma de una bolsa de compra con una marca de aprobación.](assets/agentic-wallet.png)

# ¿Y si la próxima generación de tiendas no tuviera página web?

Antes, para comprar un libro, caminabas hasta la librería. Con las .com, escribías su dirección en el navegador. Después llegaron las apps y la librería te cabía en el bolsillo. Pero ¿qué seguirá después?

**¿Qué app abres cuando todavía no sabes que el regalo perfecto es un libro?**

> «Vega, quiero regalarle algo a mi mamá. Últimamente casi no nos vemos».

Tu agente recuerda que a ella le encanta adivinar al culpable a media película. Consulta el catálogo de una librería y te propone un libro de misterios para resolver juntos, uno cada domingo.

Hasta ahora, tú ibas a la tienda. **¿Y si la tienda llegara a tu conversación?**

**Agentic Wallet** conecta una tienda con tu agente de IA mediante MCP. Tú autorizas el pago con CoDi desde tu banco. Un proyecto de **Octopus Labs** para el [Hackatón México 2026](https://hackatonmexico.com/).

**[Probar sin dinero](https://agentic-wallet-demo.up.railway.app/conectar)** · [Ver el pago real](#pago-real) · [Ver 52 domingos](#52-domingos) · [Conectar desde Codex](#conectar-desde-codex) · [CoDi del evento](#codi-del-evento) · [Arquitectura](#arquitectura) · [Pruebas](#pruebas)

## ¿Cuánto esfuerzo debería costarte elegir?

En una librería puedes decir «a mi mamá le encanta resolver misterios» y dejar que el librero te haga una buena pregunta. Frente a un buscador, te toca traducir esa misma idea a palabras clave, géneros y filtros.

En México, el comercio electrónico de bienes y servicios representó el **6.9 % del PIB en 2024**. Su valor agregado alcanzó 2.31 billones de pesos a precios corrientes y creció **7.1 % en términos reales** frente a 2023, según el [INEGI](https://www.inegi.org.mx/contenidos/saladeprensa/boletines/2026/vabcoel/vabcoel2024_CP.pdf). ¿Cuánto del trabajo de buscar y comparar podemos delegar?

### ¿Por qué tres?

La primera versión mostraba tres mouses porque eran todo el catálogo. Cuando llegamos a 30 productos, mantuvimos hasta tres por turno. Puedes recorrer los diez artículos de cada categoría diciendo «enséñame otros tres» o cambiar el criterio a mitad de la búsqueda con «mejor uno que podamos leer juntos».

**Nuestra hipótesis, pendiente de validación.** Si aún no sabes exactamente qué quieres, comparar tres opciones por turno en lugar de cinco podría requerir menos esfuerzo mental y ayudarte a elegir algo que se ajuste igual de bien a tus preferencias. En ambos casos, el agente explica su recomendación y puedes pedir más opciones.

[Cómo pondremos a prueba esta hipótesis](#experimento) · [Artículos y datos originales](#referencias)

<details>
<summary><strong>Qué encontramos en la literatura y qué decidimos construir</strong></summary>

| Pregunta | Qué encontraron otros investigadores | Nuestra decisión de diseño |
| --- | --- | --- |
| ¿Más opciones siempre dificultan elegir? | [Scheibehenne, Greifeneder y Todd (2010)](https://doi.org/10.1086/651235) analizaron 50 experimentos con 5,036 participantes. El efecto promedio fue casi nulo, con diferencias importantes entre estudios. | Mostrar una selección inicial y conservar el acceso al resto del catálogo. |
| ¿Cuándo pesa más la elección? | [Chernev, Böckenholt y Goodman (2015)](https://chernev.com/wp-content/uploads/2017/02/ChoiceOverload_JCP_2015.pdf) reunieron 99 observaciones de 7,202 participantes. Importaban la complejidad de las opciones, la dificultad de la tarea, la incertidumbre sobre las preferencias y el objetivo de la persona. | Usar las preferencias que el comprador ya expresó y aclarar las ambigüedades antes de crear un pedido. |
| ¿Puede ayudar un agente? | En una tienda simulada, [Häubl y Trifts (2000)](https://doi.org/10.1287/mksc.19.1.4.15178) observaron que una herramienta de recomendación redujo el esfuerzo de búsqueda y mejoró la calidad de las decisiones. | Filtrar primero y explicar después qué característica hace que una opción encaje mejor. |
| ¿Qué cambia al llenar la pantalla? | [Im, Ju y Johnson (2021)](https://doi.org/10.1108/JRIM-10-2020-0213) estudiaron la navegación con seguimiento ocular (90 participantes) y un segundo experimento en línea (121 participantes). La complejidad de la página influyó en la valoración de sus elementos. La atención al producto principal se mantuvo estable. | Destacar la diferencia entre productos en cada tarjeta y dejar las especificaciones para quien abra la ficha. |

Revisamos estos trabajos después de construir el prototipo. Ninguno establece que tres sea el número óptimo ni evalúa Agentic Wallet. Además, decidimos separar dos permisos. Puedes dejar que el agente prepare el pedido y conservar en tu banco la decisión de pagar.

</details>

## Tu agente compara. Tú eliges. Tú autorizas.

Le dices qué necesitas, comparas las opciones y haces el pedido en el chat. La tienda te envía una solicitud CoDi a través de Pey. Solo tú autorizas el pago en tu banco.

La tienda de prueba tiene 30 productos repartidos entre libros, teclados y mouses. Cada producto cuesta $0.01 MXN durante el evento. El surtido y el envío son ficticios. Tu agente te muestra hasta tres opciones a la vez. Puedes pedirle otras, cambiar de idea o detenerte sin comprar.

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

![Galería del evento. El Logitech G305 es inalámbrico. El Razer DeathAdder V3 y el HyperX Pulsefire Haste 2 usan cable.](assets/catalogo.png)

*Ejemplo con tres de los diez mouses del catálogo.*

> **Agente** · Elegiría el Logitech G305. Es el único inalámbrico de los tres.
>
> **Tú** · Va, compra el primero.

</details>

Cuando dices **«compra el segundo»**, tu agente conserva la oferta que viste en esa posición. La tienda comprueba precio, existencias y presupuesto. En el recorrido real, la solicitud llega a tu celular. Revisas el importe en la app del banco, decides si pagas y vuelves al chat.

> **Tú** · ¿Quedó?

Tu agente consulta el pedido y te devuelve el **mismo folio**, su estado y el saldo disponible.

## 52 domingos

*52 domingos* imagina cómo sería comprar en una librería por chat. El pago del corto es simulado.

[![52 domingos, corto completo sin sonido. Selecciona la imagen para escucharlo en YouTube.](assets/corto/52-domingos.webp)](https://youtu.be/-y5WBydgbUk)

**[▶ Ver con sonido en YouTube · 1 min 39 s](https://youtu.be/-y5WBydgbUk)** · [Subtítulos en español](assets/corto/52-domingos.es.srt)

<a name="pago-real"></a>
<a name="un-centavo-un-solo-gasto"></a>

## El futuro ya ocurrió. Costó un centavo.

[![Demostración técnica. El pedido pasa de pendiente a pagado y el servidor conserva el mismo folio.](assets/prueba/codi.webp)](https://youtu.be/HsCpH1Hl_gs)

**[▶ Ver la demostración técnica en YouTube · 59 s · sin audio](https://youtu.be/HsCpH1Hl_gs)**

La referencia **9438870** del comprobante de Banorte coincide con el folio **OCT-9438870** que ChatGPT devolvió antes y después del pago. El comprador autorizó **$0.01 MXN real** por el Logitech G305 a la **cuenta de prueba de Pey**.

El video muestra primero la galería actual en simulación. Luego sigue una sola operación a través de las capturas de ChatGPT, el comprobante de Banorte y una consulta posterior al servidor. La autorización bancaria ocurrió fuera de cámara.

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

Todos los importes están en MXN. **El disponible es idéntico antes y después del pago.** La reserva ya había descontado el centavo. Por eso consultamos el estado del pedido. Tras reiniciar Railway, persistieron un recibo y un gasto.

**Cuenta oficial del evento** · El recorrido anterior corresponde a la cuenta de prueba. El abono en la cuenta oficial sigue pendiente de verificación.

## Conectar desde Codex

Copia este mensaje en Codex si tienes un cliente con acceso a la terminal y quieres hacer la **prueba real**. Para explorar sin dinero, usa la [simulación](#prueba-sin-dinero).

> Lee https://github.com/axelrdz-4766/agentic-wallet/blob/main/AGENTS.md y conecta el MCP del evento con CoDi real. Yo completaré la autorización. Cuando tengas acceso, ayúdame a elegir un regalo para alguien que disfruta resolver misterios. Usa solo el catálogo de Agentic Wallet. Todavía no compres.

El servidor funciona en Railway. Puedes [leer la guía del agente](AGENTS.md) sin descargar el proyecto. Si tu cliente no puede agregar servidores desde el chat, abre [las instrucciones del evento](#codi-del-evento). Puede hacer falta iniciar otro chat después de conectar. Una vez conectado, elige, pide y consulta el folio en la misma conversación.

## Prueba sin dinero

Elige una sola conexión. Ambos modos muestran ofertas de un centavo. El modo te indica si hay un pago real. Puedes detenerte después de comparar.

**[Conectar la simulación](https://agentic-wallet-demo.up.railway.app/conectar)** · [Descargar el conector 0.3.2](https://agentic-wallet-demo.up.railway.app/descargas/agentic-wallet-demo-0.3.2.zip) · [Suma SHA-256](https://agentic-wallet-demo.up.railway.app/descargas/agentic-wallet-demo-0.3.2.zip.sha256)

El ZIP contiene la configuración del cliente y una guía para el agente. El servidor corre en Railway. Puedes usar la dirección directamente sin descargar nada.

```text
https://agentic-wallet-demo.up.railway.app/mcp
```

1. En [Claude web](https://agentic-wallet-demo.up.railway.app/conectar#claude), agrega un conector personalizado. En [ChatGPT web](https://agentic-wallet-demo.up.railway.app/conectar#chatgpt), agrega un servidor MCP si tu cuenta lo permite. Pega la dirección y elige OAuth con registro automático si aparece esa opción.
2. Selecciona **Conectar simulación**. Si se solicita un celular, detente y revisa la dirección.
3. Abre un chat nuevo con la conexión activa. Envía los mensajes de abajo uno por uno.

<details>
<summary>Conectar la simulación desde Codex CLI u otro cliente MCP</summary>

En Codex CLI, ejecuta una vez y completa la autorización en el navegador.

```sh
codex mcp add agentic-wallet-demo --url https://agentic-wallet-demo.up.railway.app/mcp
```

Para otros clientes, selecciona Streamable HTTP y OAuth. La disponibilidad de registro automático, permisos de escritura y tarjetas depende del cliente. [Ver los resultados por cliente](#compatibilidad).

</details>

> Usa solo Agentic Wallet. Quiero un mouse inalámbrico. Enséñame tres opciones y recomiéndame un modelo. Si no puedes consultar el catálogo, responde «Sin conectar» y detente. Todavía no compres.

Busca el modo **Simulación** o `demo`. Comprueba que aparezcan tres opciones a $0.01 MXN cada una. El orden puede cambiar según tus preferencias.

> En esta simulación, compra el primero.

> ¿Quedó? Dame el modelo, el folio y el saldo disponible.

En una sesión nueva, tras una compra simulada, el pedido debe aparecer pagado con $0.01 de gasto y $999.99 disponibles. Los permisos del cliente pueden aparecer antes de ejecutar cada herramienta.

## CoDi del evento

**Del 14 al 20 de diciembre de 2026, hora de Monterrey (UTC−6).** Al aprobar en tu banco transfieres **$0.01 MXN real** al comercio del evento. El producto y la entrega son ficticios. Participar es opcional.

Necesitas un celular mexicano con CoDi activo. Si ya usas la simulación, desactívala en este chat para evitar confusiones. El ZIP de arriba solo conecta la simulación.

<details>
<summary><strong>Conectar el servidor del evento y solicitar un solo CoDi</strong></summary>

1. Agrega **Agentic Wallet CoDi** como servidor MCP con OAuth. Usa esta dirección en tu cliente.

   ```text
   https://chequera-demo.up.railway.app/mcp
   ```

   En Codex CLI puedes usar este comando.

   ```sh
   codex mcp add agentic-wallet-evento --url https://chequera-demo.up.railway.app/mcp
   ```

2. Verifica el dominio del formulario. Introduce ahí tu propio celular CoDi de diez dígitos. Revisa el aviso y elige **Conectar para probar** si estás de acuerdo. Mantén tu número fuera del chat.
3. En un chat nuevo, pide «Usa solo Agentic Wallet CoDi. Recomiéndame un libro de misterio para leer en familia. Si no hay catálogo, detente. Todavía no compres».
4. Verifica **CoDi real** o modo `pey`, el modelo y el total de $0.01 MXN. Si decides pagar y el primero es el que quieres, di «Solicita la compra del primero por $0.01 MXN». Guarda el folio.
5. Revisa beneficiario, concepto e importe en tu app bancaria. Si algo no coincide o no reconoces al destinatario, detente. El permiso para usar la herramienta y la autorización de pago son pasos distintos.
6. Vuelve al mismo chat y pregunta «¿Quedó? Consulta ese pedido y dime el folio, el estado, lo gastado y lo disponible».

El permiso para pedir el cobro dura 30 minutos. El aviso dura 10 minutos. La prueba admite como máximo una solicitud por número cada 24 horas.

**Si la respuesta tarda**

- **Sin conectar.** Comprueba el conector en un chat nuevo. Los precios de una búsqueda web no acreditan acceso a la tienda.
- **Pendiente o vencido por verificar.** Consulta el mismo folio. Evita pedir otra compra. Si hubo un cargo, conserva el comprobante para conciliarlo.
- **Pagado.** Comprueba que coincidan folio, producto e importe. El saldo disponible por sí solo no demuestra que la tienda recibió el dinero.

Si compartes el resultado, basta con el estado y el folio de la tienda. Omite capturas bancarias, claves y datos personales.

</details>

## Arquitectura

El comprador dice «el primero». La tienda necesita saber qué producto vio, cuánto costaba y si ya lo había pedido. Cuatro herramientas del **Model Context Protocol (MCP)** conectan esa conversación con la tienda.

![El agente envía la oferta elegida. La tienda solicita un CoDi. La persona autoriza en su banco. Tras verificar el evento de Pey, la tienda devuelve el recibo al consultar.](assets/recorrido.svg)

| Cuando dices | Herramienta | Qué devuelve |
| --- | --- | --- |
| «¿Cuál me conviene?» | `buscar_productos` | Hasta tres ofertas por página, según categoría y preferencias. Incluye detalles, existencia, envío y total. |
| «¿Cuánto me queda?» | `ver_presupuesto` | Límite por compra, importe reservado, gasto y disponible. |
| «Compra el primero» | `solicitar_compra` | Folio, concepto, total y estado del pedido elegido. |
| «¿Quedó?» | `consultar_pedido` | El recibo del pedido y su efecto sobre el presupuesto. |

Cada opción conserva `oferta_id`, `total_centavos` y `solicitud_id`. Si el comprador prefiere ligereza, el HyperX puede pasar de tercero a primero. Al decir «el primero» se envía la identidad de esa oferta, sin volver a ordenar el catálogo.

<details>
<summary><strong>Qué comprueba la tienda antes de confirmar</strong></summary>

1. **Cotización.** El servidor vuelve a comprobar el total, las existencias y el presupuesto. Si cambió el precio, devuelve la oferta actualizada para que el comprador decida.
2. **Reserva.** La tienda guarda el pedido y reserva un centavo antes de [pedir a Pey la notificación CoDi](https://docs.pey.mx/docs/api/create-push-notification/). Al repetir la misma clave de solicitud recupera el pedido original.
3. **Autorización.** El comprador revisa la solicitud en su banco. Un aviso recibido solo indica que el cobro llegó.
4. **Confirmación.** Al recibir [el evento de pago de Pey](https://docs.pey.mx/docs/webhooks/codi/pn/), el servidor valida la firma, la operación y el importe. En una transacción de SQLite guarda el pago y cambia el estado del pedido. El presupuesto cuenta ese centavo como gasto una sola vez.

Si la respuesta se interrumpe, la tienda conserva la referencia para conciliar. La consulta de estado a Pey aporta información adicional. El agente solo anuncia éxito cuando la tienda devuelve `pagado`.

</details>

<details>
<summary><strong>Cómo funciona la conexión y qué datos recibe cada parte</strong></summary>

- **Tu agente** usa las preferencias que tiene en la conversación. Para buscar el mouse puede transmitir «inalámbrico» sin enviar todo el historial.
- **La tienda** conserva el catálogo, el inventario y los pedidos. El presupuesto es un límite de compra del agente, distinto del saldo de tu cuenta bancaria.
- **Pey** recibe la solicitud del comercio y le comunica el resultado del pago.
- **Tú** decides si autorizas el movimiento en la app del banco. La autorización del conector permite usar herramientas de la tienda. El banco conserva su propio proceso de aprobación.

FastAPI sirve el MCP remoto mediante Streamable HTTP. OAuth con PKCE vincula cada sesión a su presupuesto y sus pedidos. Los clientes compatibles con MCP Apps muestran las tarjetas en el chat. Los demás reciben los datos de las ofertas en texto.

En Railway, el servicio de simulación usa un banco ficticio. El servicio del evento usa credenciales de Pey en el servidor. Una réplica conserva el registro de pedidos en un volumen persistente con SQLite.

**Alcance de la tienda**

La demostración usa una tienda y 30 productos. El precio del evento es simbólico. El surtido y el envío son simulados. Una futura integración comercial necesitaría conectar inventario, pedidos y entrega de cada vendedor.

</details>

## Pruebas

**Corte del 14 de diciembre de 2026** · Monterrey, México

| Recorrido | Resultado comprobado |
| --- | --- |
| [52 domingos](#52-domingos) | La segunda oferta del catálogo local produjo un solo pedido al repetir la solicitud y el evento de pago. El banco era simulado. |
| [Simulación pública](#prueba-sin-dinero) | Desde Codex CLI elegimos el segundo libro, Un caso cada domingo. El presupuesto quedó en $999.99 MXN. Falta medir el recorrido de un visitante sin ayuda. |
| [Cuenta de prueba de Pey](#un-centavo-un-solo-gasto) | Un comprador autorizó $0.01 MXN real en Banorte. El chat recuperó el pedido pagado. |
| [Cuenta oficial del evento](#codi-del-evento) | El servicio está configurado en modo `pey`. Falta comprobar el abono de un comprador externo y la conciliación del mismo folio. |

En la revisión `da07830` del servidor pasaron **101 pruebas en Python y una en Node.js**. Ruff aprobó el análisis y el formato de 31 archivos. Usamos Python 3.13.9 y Node.js 24.21.0. Starlette emitió una advertencia de obsolescencia sobre el uso de HTTPX con TestClient.

<details>
<summary><strong>Ver las 102 pruebas por área y cómo se ejecutaron</strong></summary>

| Área | Casos | Qué comprobamos |
| --- | ---: | --- |
| Pedidos | 27 | Un cambio de precio, falta de stock o presupuesto insuficiente detienen la compra. Un reintento incierto conserva el folio. |
| OAuth | 26 | PKCE, destinos de retorno, renovación y revocación de permisos. |
| Visitantes del evento | 22 | Fechas, aislamiento, límites, búsqueda, paginación y compra por posición en las tres categorías. |
| Simulación pública | 6 | Cada sesión usa su propio presupuesto y sus propios pedidos. |
| Prototipo QR | 6 | Controles del flujo anterior. La versión del evento usa notificaciones. |
| Conversación | 5 | Se respeta el orden mostrado. Si hay ambigüedad, el agente debe aclararla. |
| Conexión de Claude | 5 | Registro y autorización del visitante en el entorno de prueba. |
| Galería | 3 | Tarjetas, ficha y recursos del catálogo. |
| Proceso MCP | 1 | Persistencia del pedido al volver a abrir el proceso. |
| Componente del chat en Node.js | 1 | La inicialización y las notificaciones posteriores se distinguen correctamente. |

Las pruebas usaron bases temporales, eventos controlados y respuestas simuladas de Pey. Una firma incorrecta, otro importe o una operación ajena dejan el pedido sin confirmar. Recibir dos veces el mismo evento produce un solo gasto.

**Cómo se obtuvo el conteo en el servidor**

Estos comandos corresponden al repositorio de desarrollo. Esta presentación contiene los resultados y los materiales para probar el servicio remoto.

```sh
uv run --locked pytest -q
node --test tests/catalog_bridge.mjs
uv run --locked ruff check app tests
uv run --locked ruff format --check app tests
```

</details>

<details>
<summary><strong>Cómo repetir la comprobación en una sesión nueva</strong></summary>

1. Abre la [simulación](#prueba-sin-dinero) en una conexión nueva. Anota cliente y versión.
2. Pide tres opciones de una categoría. Verifica que «enséñame el segundo» abra su ficha sin reservar dinero.
3. Pide comprar ese modelo en simulación. Guarda el folio y consulta «¿Quedó?» en el mismo chat.
4. Comprueba modelo, folio, estado pagado, $0.01 gastados, $0.00 reservados y $999.99 disponibles. Consultar de nuevo debe conservar esos valores.

Para cerrar la prueba oficial falta contrastar una sola operación con el abono de Pey, el evento firmado y el recibo del chat. También comprobaremos que el pedido y el saldo sobrevivan al reinicio del servicio.

</details>

## Compatibilidad

Estas observaciones corresponden a las cuentas y configuraciones ensayadas. El nombre del plan por sí solo no explica un fallo.

| Cliente | Hasta dónde llegamos |
| --- | --- |
| Claude web Free | Alta manual con OAuth. Vimos la galería, la recomendación y el recibo simulado. Falta documentar la consulta posterior. |
| ChatGPT web Pro | Alta manual y permiso de escritura. El chat recuperó el folio de la simulación y el saldo. |
| Codex CLI 0.177.3 | En un perfil limpio conectamos el servidor por OAuth, recorrimos los 30 productos y compramos el segundo libro en simulación. La consulta devolvió el mismo folio pagado. Probamos el cliente directamente, sin pedirle al modelo que lo instalara. |
| Claude Code | Detectó el servidor y pidió autorización. El ensayo terminó antes de completar OAuth. |
| ChatGPT web Free | El complemento figuraba activo. Ni el alta manual ni el ZIP dieron acceso al catálogo en esa cuenta. |
| Codex de escritorio con cuenta Free | La instalación por mensaje no registró el servidor. Tras el alta desde Complementos, el chat siguió sin herramientas utilizables. |
| Aplicaciones móviles | En iPhone no conseguimos agregar el conector. En Android revisamos el menú. Falta una compra completa en ambos. |

<details>
<summary><strong>Qué aprendimos de los intentos fallidos</strong></summary>

**Una recomendación convincente podía venir de otra tienda.** Un chat sin conexión ofreció modelos y precios externos. Ahora el primer mensaje pide detenerse si el agente no tiene acceso al catálogo. Una respuesta «Sin conectar» es más útil que comprar el producto equivocado.

**Una notificación bancaria podía llegar sin que se confirmara el pago.** En BBVA vimos un error al aprobar. En uno de los intentos, la consulta seguía en `PENDING`. No identificamos la causa. Ante una duda conservamos el folio y consultamos la misma operación antes de intentar otra compra.

**La galería no se abría en un cliente.** La notificación de inicio de MCP Apps llevaba un identificador de solicitud. Al corregir el mensaje, pudimos abrir la ficha del segundo producto tanto al tocarlo como al pedirlo por texto.

</details>

<a name="experimento"></a>

## Cómo sabremos si conviene mostrar tres opciones

**Estudio propuesto · Sin resultados todavía.** Las 102 pruebas técnicas comprueban el funcionamiento del software. Para medir lo que cuesta elegir necesitamos observar a personas tomando decisiones.

Imagina que buscas un teclado para jugar en un escritorio pequeño, quieres conservar las flechas y prefieres evitar cables. Podrías decidir en diez segundos y descubrir después que el teclado necesita un cable. Por eso mediremos tanto el esfuerzo como el cumplimiento de tus requisitos.

| Grupo | Qué verá cada participante |
| --- | --- |
| A · Catálogo | Una cuadrícula con los 30 productos y filtros por categoría. |
| B · Agente con tres opciones | Hasta tres opciones por turno, con la posibilidad de pedir más. |
| C · Agente con cinco opciones | La misma experiencia del grupo B, con hasta cinco opciones por turno. |

**La comparación principal será entre B y C para quienes aún estén explorando.** Así podremos estudiar el tamaño de cada tanda. Comparar A con B o C nos dirá cómo se comportan las experiencias completas, donde también cambian la interfaz y la ayuda del agente.

<details>
<summary><strong>Protocolo propuesto y criterios para revisar la hipótesis</strong></summary>

1. **Antes de reclutar**, fijaremos cómo identificar a quienes aún están explorando, el tamaño de la muestra, la diferencia mínima relevante en esfuerzo y el margen aceptable de pérdida de ajuste.
2. **Asignaremos al azar** a cada persona a un grupo. Cada persona indicará sus prioridades y cuánto sabe ya sobre lo que busca antes de ver el catálogo. Equilibraremos las tareas de libros, teclados y mouses. Todos tendrán el mismo inventario, precios, atributos y posibilidad de abandonar sin comprar. El ensayo será simulado, sin teléfonos ni pagos.
3. **Entre B y C** mantendremos el mismo modelo, instrucciones, orden de relevancia y criterio de recomendación. Solo variará el número de opciones por turno. Registraremos qué productos se mostraron y en qué orden.
4. **Medida principal.** Al elegir o abandonar, cada persona calificará el esfuerzo mental de 1 a 7. Mediremos también qué proporción de las prioridades declaradas cumple el producto elegido. Mediremos el tiempo hasta elegir o abandonar, el número de interacciones, la tasa de abandono, la satisfacción y la confianza.
5. **Decisión.** Estimaremos las diferencias entre grupos con intervalos de confianza del 95 %. Solo consideraremos respaldada la hipótesis si tres reduce el esfuerzo en una magnitud relevante y conserva el ajuste dentro del margen previsto. Revisaremos también si aumentan los abandonos. Si la evidencia resulta insuficiente, lo diremos.

Si cinco opciones funcionan mejor para quienes saben exactamente qué buscan, probaríamos una selección que se adapte a esa certeza. Si una persona ya pidió un modelo concreto, ¿para qué obligarla a comparar?

</details>

## Qué puedes usar hoy

Hoy puedes conectar tu agente al servicio alojado y probar una compra. Este repositorio incluye la guía de conexión, la presentación y las pruebas documentadas.

**Próximo paso · Núcleo abierto.** Después del hackatón queremos publicar un servidor MCP de referencia con un catálogo sustituible, un banco simulado y pruebas para que cada comercio pueda adaptarlo. El código del servidor y su licencia siguen pendientes de publicación.

La operación en producción y una futura red de comercios se gestionarán por separado. La demostración actual conecta una sola tienda.

## Una conexión, muchas tiendas

Hoy conectamos una tienda. Imagina que mañana pudieras decir «Vega, ponme el paquete de siempre» o «Encuéntrame unos audífonos por menos de mil pesos que lleguen el viernes».

Tu agente ya conoce tus preferencias y tu presupuesto. **¿Por qué tendrías que presentarte de nuevo en cada tienda?**

> **Durante décadas, optimizamos las tiendas para que las personas encontraran productos.**
>
> **Quizá sea momento de optimizar los productos para que los agentes encuentren lo que las personas necesitan.**

---

## Referencias

1. Häubl, G. y Trifts, V. (2000). [Consumer Decision Making in Online Shopping Environments: The Effects of Interactive Decision Aids](https://doi.org/10.1287/mksc.19.1.4.15178). *Marketing Science*, 19(1), 4–21.
2. Scheibehenne, B., Greifeneder, R. y Todd, P. M. (2010). [Can There Ever Be Too Many Options? A Meta-Analytic Review of Choice Overload](https://doi.org/10.1086/651235). *Journal of Consumer Research*, 37(3), 409–425.
3. Chernev, A., Böckenholt, U. y Goodman, J. (2015). [Choice Overload: A Conceptual Review and Meta-Analysis](https://doi.org/10.1016/j.jcps.2014.08.002). *Journal of Consumer Psychology*, 25(2), 333–358. [Texto completo en PDF](https://chernev.com/wp-content/uploads/2017/02/ChoiceOverload_JCP_2015.pdf).
4. Im, H., Ju, H. W. y Johnson, K. K. P. (2021). [Beyond Visual Clutter: The Interplay Among Products, Advertisements, and the Overall Webpage](https://doi.org/10.1108/JRIM-10-2020-0213). *Journal of Research in Interactive Marketing*, 15(4), 804–821.
5. INEGI (18 de febrero de 2026). [Valor Agregado Bruto del Comercio Electrónico 2024](https://www.inegi.org.mx/contenidos/saladeprensa/boletines/2026/vabcoel/vabcoel2024_CP.pdf). Comunicado de prensa 9/26. Resultados preliminares.

**Octopus Labs** · Monterrey, México · Hackatón México 2026

[Volver al inicio](#inicio) · [Conectar la simulación](https://agentic-wallet-demo.up.railway.app/conectar) · [Ver el registro del chat](#un-centavo-un-solo-gasto)

Para presentar sin conexión, descarga el repositorio en **Code → Download ZIP**. Extrae la carpeta completa y abre [Agentic-Wallet.html](Agentic-Wallet.html) en tu navegador. Los videos y las imágenes están incluidos. Para probar el servicio en un chat necesitas internet.
