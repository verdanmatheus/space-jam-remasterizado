/* ==========================================================================
   SPACE JAM (1996) REMASTERIZADO: Match the Monstars (página jogos)

   Qual Monstar cada Nerdluck vira? Este jogo roda no navegador: não guarda
   nada, então não precisa de servidor. Para mudar as rodadas, edite só RODADAS.

   O quiz dos Looney Tunes não está mais aqui: as perguntas ficam no banco e
   a correção é feita no servidor (app/jogos/routes.py).
   ========================================================================== */

// Pasta das imagens do jogo: vem do HTML (data-pasta-imagens), montada pelo url_for do Flask
const secaoMatch = document.getElementById('monstars');
const PASTA_MATCH = secaoMatch ? secaoMatch.dataset.pastaImagens : '';

const RODADAS = [
  { nerdluck: 'nerdluck1.png', correta: 'zilch',  animacao: 'orange.gif' },
  { nerdluck: 'nerdluck2.png', correta: 'null',   animacao: 'green.gif'  },
  { nerdluck: 'nerdluck3.png', correta: 'bupkus', animacao: 'purple.gif' },
  { nerdluck: 'nerdluck4.png', correta: 'nada',   animacao: 'red.gif'    },
  { nerdluck: 'nerdluck5.png', correta: 'void',   animacao: 'blue.gif'   }
];

const match = {
  numero: document.getElementById('match-numero'),
  total: document.getElementById('match-total'),
  trilha: document.getElementById('match-trilha'),
  nerdluck: document.getElementById('match-nerdluck'),
  opcoes: document.getElementById('match-opcoes'),
  feedback: document.getElementById('match-feedback'),
  proximo: document.getElementById('match-proximo'),
  atual: 0,
  resolvida: false   // vira true quando a pessoa acerta a rodada atual
};

// Trilha de progresso: uma bola por rodada, criada a partir de RODADAS
// (assim o número de rodadas existe num lugar só).
function criarTrilha() {
  RODADAS.forEach(function () {
    match.trilha.appendChild(document.createElement('li'));
  });
}

// Bola cheia = rodada acertada; bola quicando = rodada atual; bola apagada = ainda não jogou.
function atualizarTrilha() {
  Array.from(match.trilha.children).forEach(function (bola, indice) {
    const feita = indice < match.atual || (indice === match.atual && match.resolvida);
    bola.classList.toggle('feita', feita);
    bola.classList.toggle('atual', !feita && indice === match.atual);
  });
}

function mostrarRodada() {
  const rodada = RODADAS[match.atual];

  match.resolvida = false;
  match.numero.textContent = match.atual + 1;
  match.total.textContent = RODADAS.length;
  match.nerdluck.src = PASTA_MATCH + rodada.nerdluck;
  match.nerdluck.alt = 'Nerdluck número ' + (match.atual + 1) + ', sem cor';
  match.feedback.innerHTML = '';
  match.proximo.classList.add('d-none');
  match.opcoes.classList.remove('d-none');

  // Toda rodada começa limpa: o verde do acerto e o vermelho dos erros da rodada anterior saem
  match.opcoes.querySelectorAll('.acertou, .errou').forEach(function (botao) {
    botao.classList.remove('acertou', 'errou');
    botao.removeAttribute('aria-disabled');
  });

  atualizarTrilha();

  // Reinicia a animação de entrada do Nerdluck (tira a classe, força o navegador a notar, põe de volta)
  match.nerdluck.classList.remove('entrando');
  void match.nerdluck.offsetWidth;
  match.nerdluck.classList.add('entrando');
}

const AudioCtx = window.AudioContext || window.webkitAudioContext;
let audioCtx = null;

function tocarNotas(notas) {
  if (!AudioCtx) return;
  try {
    if (!audioCtx) audioCtx = new AudioCtx();
    if (audioCtx.state === 'suspended') audioCtx.resume();
    let inicio = audioCtx.currentTime;
    notas.forEach(function ([freq, duracao, tipo]) {
      const osc = audioCtx.createOscillator();
      const ganho = audioCtx.createGain();
      osc.type = tipo || 'sine';
      osc.frequency.setValueAtTime(freq, inicio);
      ganho.gain.setValueAtTime(0.12, inicio);
      ganho.gain.exponentialRampToValueAtTime(0.001, inicio + duracao);
      osc.connect(ganho);
      ganho.connect(audioCtx.destination);
      osc.start(inicio);
      osc.stop(inicio + duracao);
      inicio += duracao * 0.85;
    });
  } catch (e) {
    // Ignora se o navegador bloquear áudio automático
  }
}

function tocarSom(tipo) {
  if (tipo === 'acerto') tocarNotas([[523.25, 0.11, 'triangle'], [659.25, 0.18, 'triangle']]);
  else if (tipo === 'vitoria') tocarNotas([[523.25, 0.1, 'triangle'], [659.25, 0.1, 'triangle'], [783.99, 0.25, 'triangle']]);
  else if (tipo === 'erro') tocarNotas([[220, 0.12, 'sawtooth'], [165, 0.18, 'sawtooth']]);
}

function escolherMonstar(botaoEscolhido) {
  // Depois de acertar, ou num Monstar que já errou nesta rodada, o clique não faz nada
  if (match.resolvida || botaoEscolhido.getAttribute('aria-disabled') === 'true') {
    return;
  }

  const nome = botaoEscolhido.dataset.monstar;
  const rodada = RODADAS[match.atual];

  if (nome === rodada.correta) {
    match.resolvida = true;
    botaoEscolhido.classList.add('acertou');
    match.opcoes.classList.add('d-none');

    const ultima = match.atual === RODADAS.length - 1;
    tocarSom(ultima ? 'vitoria' : 'acerto');
    match.feedback.innerHTML =
      '<img src="' + PASTA_MATCH + 'g-right.png" alt="Certo!" width="158" height="44"><br>' +
      '<img src="' + PASTA_MATCH + rodada.animacao + '" alt="Animação do Nerdluck virando o Monstar ' +
      nome.toUpperCase() + '" class="mt-2">' +
      '<p class="mt-2 mb-0">Isso! Este Nerdluck vira o Monstar <strong>' + nome.toUpperCase() + '</strong>.' +
      (ultima ? ' Você descobriu os ' + RODADAS.length + ' Monstars!' : '') + '</p>';

    atualizarTrilha();
    match.proximo.textContent = ultima ? 'Jogar de novo' : 'Próximo Nerdluck';
    match.proximo.classList.remove('d-none');
    match.proximo.focus();
  } else {
    // aria-disabled (e não disabled) para o botão continuar na ordem do teclado
    tocarSom('erro');
    botaoEscolhido.classList.add('errou');
    botaoEscolhido.setAttribute('aria-disabled', 'true');
    match.feedback.innerHTML =
      '<img src="' + PASTA_MATCH + 'g-wrong.png" alt="Errado!" width="136" height="34">' +
      '<p class="mt-2 mb-0">Não é o ' + nome.toUpperCase() + '. Tente de novo!</p>';
  }
}

if (match.nerdluck) {
  match.opcoes.querySelectorAll('[data-monstar]').forEach(function (botao) {
    botao.addEventListener('click', function () {
      escolherMonstar(botao);
    });
  });

  match.proximo.addEventListener('click', function () {
    match.atual = (match.atual + 1) % RODADAS.length;  // depois do último, volta ao primeiro
    mostrarRodada();
    match.opcoes.querySelector('[data-monstar]').focus();   // o teclado continua de onde parou
  });

  criarTrilha();
  mostrarRodada();
}
