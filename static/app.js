// ================= Utilidades =================
const $ = (selector) => document.querySelector(selector);

function escapar(texto) {
  return texto.replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);
}

/** Markdown mínimo y seguro: se escapa todo primero y después se aplican los formatos. */
function markdown(texto) {
  const bloques = [];
  let html = escapar(texto).replace(/```[\w-]*\n?([\s\S]*?)(```|$)/g, (_, codigo) => {
    bloques.push(`<pre>${codigo.trim()}</pre>`);
    return `\u0000${bloques.length - 1}\u0000`;
  });
  html = html
    .replace(/`([^`\n]+)`/g, '<code>$1</code>')
    .replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>')
    .replace(/\[(\d+)\]/g, '<span class="cita">[$1]</span>');

  // Recorre línea a línea: párrafos, listas (con anidación por sangría) y bloques de código
  let salida = '';
  let parrafo = [];
  const listas = []; // pila de listas abiertas: { tipo: 'ul' | 'ol', sangria }

  const cerrarParrafo = () => {
    if (parrafo.length) salida += `<p>${parrafo.join('<br>')}</p>`;
    parrafo = [];
  };
  const cerrarListas = (hastaSangria = -1) => {
    while (listas.length && listas.at(-1).sangria > hastaSangria) salida += `</li></${listas.pop().tipo}>`;
  };

  for (const linea of html.split('\n')) {
    const item = linea.match(/^(\s*)([-*•]|\d+[.)])\s+(.*)$/);
    if (item) {
      cerrarParrafo();
      const sangria = item[1].length;
      const tipo = /\d/.test(item[2]) ? 'ol' : 'ul';
      const abrir = () => {
        salida += tipo === 'ol' ? `<ol start="${parseInt(item[2], 10)}">` : '<ul>';
        listas.push({ tipo, sangria });
      };
      cerrarListas(sangria);
      const actual = listas.at(-1);
      if (actual && actual.sangria === sangria && actual.tipo === tipo) salida += '</li>';
      else if (actual && actual.sangria === sangria) {
        salida += `</li></${listas.pop().tipo}>`;
        abrir();
      } else abrir(); // primera lista o sublista dentro del elemento abierto
      salida += `<li>${item[3]}`;
    } else if (/^#{1,6}\s+/.test(linea)) {
      cerrarParrafo();
      cerrarListas();
      salida += `<h4>${linea.replace(/^#{1,6}\s+/, '')}</h4>`;
    } else if (!linea.trim()) {
      cerrarParrafo(); // una línea en blanco no cierra la lista: la IA suele separar así los puntos
    } else if (/^\u0000\d+\u0000$/.test(linea.trim())) {
      cerrarParrafo();
      cerrarListas();
      salida += linea.trim();
    } else if (listas.length && /^\s+/.test(linea)) {
      salida += '<br>' + linea.trim(); // continuación sangrada de un elemento de la lista
    } else {
      cerrarListas();
      parrafo.push(linea);
    }
  }
  cerrarParrafo();
  cerrarListas();
  return salida.replace(/\u0000(\d+)\u0000/g, (_, i) => bloques[i]);
}

/** Hace una petición POST y va llamando a `alRecibir` con el texto acumulado según llega. */
async function streamPost(url, cuerpo, alRecibir) {
  const respuesta = await fetch(url, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(cuerpo),
  });
  const lector = respuesta.body.getReader();
  const decodificador = new TextDecoder();
  let total = '';
  while (true) {
    const { value, done } = await lector.read();
    if (done) break;
    total += decodificador.decode(value, { stream: true });
    alRecibir(total);
  }
  return total;
}

// ================= Estado de Ollama =================
async function comprobarEstado() {
  const estado = $('#estado');
  try {
    const { ollama } = await (await fetch('/api/estado')).json();
    estado.className = 'estado ' + (ollama.ok ? 'ok' : 'error');
    estado.lastElementChild.textContent = ollama.ok
      ? `${ollama.modelo} listo`
      : ollama.error || `Falta el modelo: ollama pull ${ollama.modelo}`;
  } catch {
    estado.className = 'estado error';
    estado.lastElementChild.textContent = 'Servidor no disponible';
  }
}
comprobarEstado();

// ================= Pestañas =================
document.querySelectorAll('.pestana').forEach((pestana) => {
  pestana.addEventListener('click', () => {
    document.querySelectorAll('.pestana, .panel').forEach((el) => el.classList.remove('activa', 'activo'));
    pestana.classList.add('activa');
    $('#' + pestana.dataset.panel).classList.add('activo');
  });
});

// ================= Chat =================
const historial = [];
const cajaMensajes = $('#mensajes');
const entradaChat = $('#texto-chat');

function anadirMensaje(rol, texto) {
  $('.bienvenida')?.remove();
  const div = document.createElement('div');
  div.className = `mensaje ${rol === 'user' ? 'usuario' : 'ia'}`;
  div.innerHTML = `<div class="contenido">${markdown(texto)}</div>`;
  cajaMensajes.appendChild(div);
  cajaMensajes.scrollTop = cajaMensajes.scrollHeight;
  return div;
}

async function enviarChat(texto) {
  texto = texto.trim();
  if (!texto) return;
  historial.push({ role: 'user', content: texto });
  anadirMensaje('user', texto);
  entradaChat.value = '';
  entradaChat.style.height = '';
  $('#enviar-chat').disabled = true;

  const burbuja = anadirMensaje('assistant', '');
  burbuja.classList.add('escribiendo');
  const respuesta = await streamPost('/api/chat', { mensajes: historial }, (parcial) => {
    burbuja.firstElementChild.innerHTML = markdown(parcial);
    cajaMensajes.scrollTop = cajaMensajes.scrollHeight;
  });
  burbuja.classList.remove('escribiendo');
  historial.push({ role: 'assistant', content: respuesta });
  $('#enviar-chat').disabled = false;
  entradaChat.focus();
}

$('#form-chat').addEventListener('submit', (e) => {
  e.preventDefault();
  enviarChat(entradaChat.value);
});
entradaChat.addEventListener('keydown', (e) => {
  if (e.key === 'Enter' && !e.shiftKey) {
    e.preventDefault();
    enviarChat(entradaChat.value);
  }
});
entradaChat.addEventListener('input', () => {
  entradaChat.style.height = 'auto';
  entradaChat.style.height = entradaChat.scrollHeight + 'px';
});
document.querySelectorAll('.sugerencias button').forEach((b) => b.addEventListener('click', () => enviarChat(b.textContent)));

// ================= Buscador semántico =================
/** Texto de un resultado: sin marcas de título, recortado y con el código en línea resaltado. */
function fragmento(texto) {
  const limpio = texto.replace(/^#+\s*/gm, '').replace(/\s+/g, ' ');
  const corto = limpio.length > 380 ? limpio.slice(0, 380) + '…' : limpio;
  return escapar(corto).replace(/`([^`]+)`/g, '<code>$1</code>');
}

$('#form-buscar').addEventListener('submit', async (e) => {
  e.preventDefault();
  const consulta = $('#consulta').value.trim();
  if (!consulta) return;
  const resultados = $('#resultados');
  const boton = e.submitter;
  boton.disabled = true;
  resultados.innerHTML = '<p class="tenue centrado">Buscando por significado… (la primera vez se cargan el modelo y el índice)</p>';
  $('#respuesta-rag').classList.add('oculto');

  const datos = await (await fetch('/api/buscar', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ consulta }),
  })).json();

  $('#info-indice').textContent = `${datos.fragmentos} fragmentos indexados`;
  resultados.innerHTML = datos.resultados.length
    ? datos.resultados.map((r, i) => `
      <article class="resultado">
        <div class="resultado-cabecera">
          <h4><span>[${i + 1}]</span>${escapar(r.titulo)}</h4>
          <div class="similitud"><div class="barra"><i style="width:${r.similitud}%"></i></div>${r.similitud}%</div>
        </div>
        <p>${fragmento(r.texto)}</p>
        <div class="fuente">${escapar(r.archivo)} · caracteres ${r.inicio}–${r.fin}</div>
      </article>`).join('')
    : '<p class="tenue centrado">Sin resultados.</p>';

  if ($('#usar-rag').checked && datos.resultados.length) {
    $('#respuesta-rag').classList.remove('oculto');
    const destino = $('#texto-rag');
    destino.innerHTML = '<p class="tenue">Generando respuesta…</p>';
    await streamPost('/api/rag', { consulta }, (parcial) => (destino.innerHTML = markdown(parcial)));
  }
  boton.disabled = false;
});

// ================= Saneador =================
const EJEMPLO_SANEADOR =
  'bueno pues hoy vamos a ver como montar una api con flask lo primero que necesitamos es instalar flask con pip y crear un archivo app py dentro creamos la aplicacion y definimos una ruta que devuelva un json con los productos vale y luego desde javascript hacemos un fetch a esa ruta y pintamos los productos en la pagina importante acordarse de que fetch devuelve una promesa asi que usamos await o then lo siguiente que haremos es conectar la api con la base de datos mysql para que los productos no esten escritos a mano sino que vengan de una tabla para eso usamos el conector de mysql y siempre siempre consultas preparadas para evitar la inyeccion sql';

$('#ejemplo-saneador').addEventListener('click', () => ($('#texto-sucio').value = EJEMPLO_SANEADOR));

$('#sanear').addEventListener('click', async (e) => {
  const texto = $('#texto-sucio').value.trim();
  if (!texto) return;
  e.target.disabled = true;
  const destino = $('#texto-limpio');
  destino.innerHTML = '<p class="tenue">Procesando…</p>';
  await streamPost('/api/sanear', { texto }, (parcial) => (destino.innerHTML = markdown(parcial)));
  e.target.disabled = false;
});

$('#copiar').addEventListener('click', () => navigator.clipboard.writeText($('#texto-limpio').innerText));
