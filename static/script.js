const btn = document.getElementById('cta');
const msg = document.getElementById('message');

btn.addEventListener('click', () => {
  msg.textContent = 'Funciona! Agora é só editar os arquivos para sua landing ficar do seu jeito.';
});

