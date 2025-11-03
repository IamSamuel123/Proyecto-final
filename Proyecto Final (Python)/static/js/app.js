// Pequeñas mejoras de experiencia (placeholder)
document.addEventListener('DOMContentLoaded', function(){
  const forms = document.querySelectorAll('.auth-form');
  forms.forEach(f=> f.addEventListener('submit', ()=>{
    const btn = f.querySelector('button[type=submit]');
    if(btn){ btn.disabled = true; btn.textContent = 'Procesando...'; }
  }));
});
