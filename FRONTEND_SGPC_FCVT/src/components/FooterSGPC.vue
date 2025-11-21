<template>
  <footer class="footer">

    <div class="footer-container">

      <!-- SECCIÓN IZQUIERDA -->
      <div class="footer-brand">
        <h2 class="footer-logo">
          <span>SGPC</span> FCVT
        </h2>
        <p class="footer-desc">
          Sistema de Gestión de Producción Científica  
          Facultad de Ciencias de la Vida y Tecnologías – ULEAM
        </p>
      </div>

      <!-- SECCIÓN ENLACES -->
      <div class="footer-links">
        <h4>Enlaces rápidos</h4>
        <ul>
          <li @click="$router.push('/inicio')">Inicio</li>
          <li @click="$router.push('/home')">Panel principal</li>
          <li @click="$router.push('/profile')">Perfil</li>
          <li @click="$router.push('/tipos-publicacion')">Publicaciones</li>
        </ul>
      </div>

      <!-- SECCIÓN CONTACTO -->
      <div class="footer-contact">
        <h4>Contacto</h4>
        <p>Email: <span>fcvt@uleam.edu.ec</span></p>
        <p>Dirección: <span>Campus ULEAM, Manta - Ecuador</span></p>
      </div>

    </div>

    <!-- COPY -->
    <div class="footer-copy">
      © {{ new Date().getFullYear() }} SGPC-FCVT · Todos los derechos reservados
    </div>

  </footer>
</template>

<style scoped>
/* ===========================================================
   FOOTER INSTITUCIONAL — SGPC-FCVT
   Ultra-limpio · Professional · Glass · Minimalista
=========================================================== */

.footer {
  width: 100%;
  background: rgba(255, 255, 255, 0.70);
  backdrop-filter: blur(14px);
  border-top: 1px solid rgba(226, 232, 240, 0.8);
  padding: 40px 20px 18px 20px;
  margin-top: 60px;
  box-shadow: 0 -6px 16px rgba(0, 0, 0, 0.04);
}

.footer-container {
  max-width: 1400px;
  margin: 0 auto;
  display: grid;
  grid-template-columns: 1.3fr 1fr 1fr;
  gap: 2.5rem;
}

/* ==================== BRAND ==================== */
.footer-logo {
  font-size: 1.8rem;
  font-weight: 700;
  color: #1e293b;
}

.footer-logo span {
  color: #2563eb;
}

.footer-desc {
  margin-top: 10px;
  font-size: 0.95rem;
  color: #475569;
  line-height: 1.4;
}

/* ==================== LINKS ==================== */
.footer-links h4,
.footer-contact h4 {
  font-size: 1.1rem;
  color: #1e40af;
  margin-bottom: 10px;
  font-weight: 600;
}

.footer-links ul {
  list-style: none;
  padding: 0;
}

.footer-links ul li {
  padding: 6px 0;
  font-size: 0.95rem;
  cursor: pointer;
  color: #334155;
  transition: 0.2s ease;
}

.footer-links ul li:hover {
  color: #2563eb;
  transform: translateX(4px);
}

/* ==================== CONTACTO ==================== */
.footer-contact p {
  font-size: 0.95rem;
  color: #334155;
  margin: 6px 0;
}

.footer-contact span {
  color: #2563eb;
  font-weight: 500;
}

/* ==================== COPY ==================== */
.footer-copy {
  text-align: center;
  padding-top: 25px;
  margin-top: 25px;
  font-size: 0.85rem;
  color: #64748b;
  border-top: 1px solid rgba(226, 232, 240, 0.8);
}

/* ==================== RESPONSIVE ==================== */
@media (max-width: 900px) {
  .footer-container {
    grid-template-columns: 1fr 1fr;
  }
}

@media (max-width: 650px) {
  .footer-container {
    grid-template-columns: 1fr;
    text-align: center;
  }

  .footer-links ul li:hover {
    transform: none;
  }
}
</style>
