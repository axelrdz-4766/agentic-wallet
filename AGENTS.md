# Conectar Agentic Wallet desde un agente

La tienda corre en Railway. Para consultarla basta un cliente MCP con Streamable HTTP y OAuth. Esta carpeta contiene la presentación y el material de conexión. No hace falta ejecutar el HTML, instalar dependencias del servidor, crear cuentas de desarrollador ni configurar llaves de Pey.

## Elegir el recorrido

Respeta el modo que pidió la persona. Si solo quiere explorar, usa la simulación. Si tienes autorización para registrar el servidor, usa la configuración MCP de tu cliente o el comando correspondiente de Codex CLI. Reutiliza la conexión si el nombre y la URL coinciden. Ante un nombre ya usado con otra dirección, detente y explica el conflicto. Nunca reemplaces otros conectores.

**Simulación sin dinero ni teléfono**

```sh
codex mcp add agentic-wallet-demo --url https://agentic-wallet-demo.up.railway.app/mcp
```

**Evento con CoDi real de $0.01 MXN** · Solo si el comprador elige este modo, del 14 al 20 de diciembre de 2026, hora de Monterrey. El producto y el envío son ficticios.

```sh
codex mcp add agentic-wallet-evento --url https://chequera-demo.up.railway.app/mcp
```

La persona completa OAuth en su navegador. En el evento, el celular se ingresa solo en el formulario de chequera-demo.up.railway.app. Nunca solicites teléfono, clave, token ni datos bancarios en la conversación. Si hace falta iniciar sesión después del alta, usa `codex mcp login` con el nombre del servidor elegido. Si el cliente no permite instalar desde el chat, muestra la URL correcta para agregarla manualmente mediante OAuth. Si hace falta recargar las herramientas, indica que se abra un chat nuevo tras conectar.

## Comprobar la conexión y comparar

Comprueba que el servidor elegido ofrece `buscar_productos`, `ver_presupuesto`, `solicitar_compra` y `consultar_pedido`. Si faltan, responde «Sin conectar» y explica el paso pendiente. Evita sustituir el catálogo por resultados de internet.

1. Usa `buscar_productos` con `categoria` igual a `libros`, `teclados` o `mouses`. En `consulta` incluye solo atributos del producto, por ejemplo «misterio familia». Si piden más, respeta los filtros y avanza una `pagina` cuando `hay_mas` sea verdadero.
2. Verifica `modo` y `total_centavos` en cada oferta. La simulación devuelve `demo` y el evento devuelve `pey`. Cada opción cuesta un centavo con envío incluido. Si algo difiere, detente.
3. Compara hasta tres opciones en el orden recibido. Explica en una frase cuál encaja mejor. Si hay tarjetas, evita repetirlas. Para ampliar una opción usa su `oferta_id` en `detalle_de`. Conserva la lista visible y espera la decisión.

## Una sola compra

Instalar, recomendar o ampliar una ficha nunca autoriza una compra. Solo ante una petición explícita y una selección clara llama a `solicitar_compra` con los valores originales de `oferta_id`, `total_centavos` y `solicitud_id` de esa opción. No cambies el orden ni inventes identificadores. Si cambian las condiciones, espera la decisión del comprador.

Comunica el folio y el estado. En modo real, el comprador verifica el importe y el beneficiario y decide en su banco. Para «¿quedó?» usa `consultar_pedido` con ese mismo folio. Informa el estado, el gasto, la reserva y el saldo en MXN. Solo `pagado` confirma el pedido. Si tarda, vuelve a consultar ese folio sin generar otro cobro.
