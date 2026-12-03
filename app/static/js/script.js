/* ==========================================================================
   SPACE JAM (1996) REMASTERIZADO: scripts usados em todas as páginas

   1. Lightbox: abre as fotos ampliadas numa janela (modal do Bootstrap)
   2. Botão "voltar ao topo"
   3. Imprimir desenho (livro de colorir da Junior Jam)
   4. Frases do Filme (sons da Trilha Sonora)
   5. Títulos animados (letras que piscam em onda)

   O menu e o mapa do site do rodapé são montados pelo Flask, a partir do
   app/navegacao.py: não precisam de JavaScript.
   ========================================================================== */


/* 1. LIGHTBOX
   Links com data-lightbox abrem a imagem na janela #lightbox, com o alt da
   miniatura como legenda. Sem JavaScript, o link abre a imagem direto. */
const lightbox = document.getElementById('lightbox');

if (lightbox) {
  const janelaModal = new bootstrap.Modal(lightbox);
  const imagemGrande = lightbox.querySelector('.lightbox-imagem');
  const legenda = lightbox.querySelector('.lightbox-legenda');

  document.querySelectorAll('[data-lightbox]').forEach(function (link) {
    link.addEventListener('click', function (evento) {
      evento.preventDefault();
      const miniatura = link.querySelector('img');
      const texto = miniatura ? miniatura.alt : '';

      imagemGrande.src = link.href;
      imagemGrande.alt = texto;
      legenda.textContent = texto;
      janelaModal.show();
    });
  });
}


/* 2. VOLTAR AO TOPO: o botão aparece depois de rolar a página */
const botaoTopo = document.querySelector('.btn-topo');

if (botaoTopo) {
  window.addEventListener('scroll', function () {
    botaoTopo.classList.toggle('visivel', window.scrollY > 600);
  });

  botaoTopo.addEventListener('click', function () {
    window.scrollTo({ top: 0, behavior: 'smooth' });
  });
}


/* 3. IMPRIMIR DESENHO
   Links com data-imprimir abrem o desenho numa aba nova e chamam a impressão quando ele
   termina de carregar. Se o navegador bloquear a aba nova, o link abre a imagem normalmente. */
document.querySelectorAll('[data-imprimir]').forEach(function (link) {
  link.addEventListener('click', function (evento) {
    const aba = window.open(link.href, '_blank');
    if (!aba) {
      return;   // aba bloqueada: o próprio link abre a imagem
    }
    evento.preventDefault();
    aba.addEventListener('load', function () {
      aba.print();
    });
  });
});


/* 4. FRASES DO FILME (Trilha Sonora)
   Cada botão data-som toca o seu arquivo no player <audio id="player-frases">.
   Tocar outra frase para a anterior; clicar de novo na mesma para. */
const player = document.getElementById('player-frases');

if (player) {
  let botaoTocando = null;

  function pararSom() {
    player.pause();
    if (botaoTocando) {
      botaoTocando.classList.remove('tocando');
      botaoTocando.setAttribute('aria-pressed', 'false');
      botaoTocando = null;
    }
  }

  document.querySelectorAll('[data-som]').forEach(function (botao) {
    botao.addEventListener('click', function () {
      const mesmoBotao = botao === botaoTocando;
      pararSom();
      if (mesmoBotao) return;

      player.src = botao.dataset.som;
      player.play();
      botao.classList.add('tocando');
      botao.setAttribute('aria-pressed', 'true');
      botaoTocando = botao;
    });
  });

  player.addEventListener('ended', pararSom);
}


/* 5. TÍTULOS ANIMADOS
   Cada título com a classe "titulo-animado" é separado em palavras e letras. Quando o
   título aparece na tela, ganha a classe "animando" e o CSS faz as letras piscarem em
   onda uma vez. Sem JavaScript, o título aparece como texto normal, já colorido. */
const observadorDeTitulos = 'IntersectionObserver' in window
  ? new IntersectionObserver(function (entradas) {
      entradas.forEach(function (entrada) {
        if (entrada.isIntersecting) {
          entrada.target.classList.add('animando');
          observadorDeTitulos.unobserve(entrada.target);   // anima só uma vez
        }
      });
    }, { threshold: 0.6 })
  : null;

document.querySelectorAll('.titulo-animado').forEach(function (titulo) {
  const texto = titulo.textContent.trim();
  let numeroDaLetra = 0;

  // O leitor de tela lê o título inteiro, e não letra por letra
  titulo.setAttribute('aria-label', texto);
  titulo.textContent = '';

  texto.split(' ').forEach(function (palavra, posicao) {
    if (posicao > 0) {
      titulo.appendChild(document.createTextNode(' '));
    }
    const caixa = document.createElement('span');
    caixa.className = 'palavra';
    caixa.setAttribute('aria-hidden', 'true');

    Array.from(palavra).forEach(function (letra) {
      const caixaDaLetra = document.createElement('span');
      caixaDaLetra.className = 'letra';
      caixaDaLetra.style.setProperty('--i', numeroDaLetra);
      caixaDaLetra.textContent = letra;
      caixa.appendChild(caixaDaLetra);
      numeroDaLetra += 1;
    });
    titulo.appendChild(caixa);
  });

  if (observadorDeTitulos) {
    observadorDeTitulos.observe(titulo);
  } else {
    titulo.classList.add('animando');   // navegador antigo: anima logo
  }
});
