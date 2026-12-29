<template>
  <div class="ac3-portada">
    <img
      class="ac3-logo"
      src="~../../static/images/ac3_logo.png"
      alt="Logo de AC3, Asociación de Cartografía Colaborativa de Colombia"
    />
    <h1>Osmose Colombia · AC3</h1>
    <p class="ac3-lead">
      Control de calidad de los datos de OpenStreetMap. Muestra en el mapa
      posibles errores para que la comunidad los revise y los corrija.
    </p>
    <p>
      <router-link class="ac3-boton" to="map/">Abrir el mapa de avisos</router-link>
    </p>

    <h2>Qué cubre</h2>
    <ul>
      <li>Toda Colombia, actualizada una vez al mes.</li>
      <li>Zonas de mapatones, cuando hay uno en curso.</li>
    </ul>

    <h2>Alertas propias de AC3</h2>
    <p>
      Además de las alertas normales de Osmose, aquí corren reglas de la
      comunidad sobre aceras, cruces y bordillos, pensadas para que los mapas
      sirvan a peatones y a personas en silla de ruedas. En el mapa salen en el
      grupo <b>«AC3: aceras y cruces»</b>, con marcador verde y la letra A. Al
      hacer clic en una alerta se ve la explicación y cómo corregirla.
    </p>
    <h3>Cruces (highway=crossing)</h3>
    <ul>
      <li>
        <b>Valores de crossing obsoletos</b> (traffic_signals, uncontrolled,
        unmarked, marked, zebra, island y similares): desde diciembre de 2026 se
        usan dos etiquetas separadas, <code>crossing:signals</code> (si hay
        semáforo) y <code>crossing:markings</code> (qué pintura tiene). Varias
        se corrigen con un clic.
      </li>
      <li>
        <b>Cruce sin datos</b>: no dice si tiene semáforo ni si tiene pintura.
        Hay que mirarlo en terreno o en fotos de calle.
      </li>
    </ul>
    <h3>Bordillos (barrier=kerb)</h3>
    <ul>
      <li>
        <b>Bordillo sin tipo</b>: falta <code>kerb=flush</code> (al ras),
        <code>lowered</code> (rebajado, hasta unos 3 cm) o
        <code>raised</code> (alto). Es el dato clave para saber si una silla de
        ruedas pasa.
      </li>
      <li>
        <b>Altura mal escrita</b>: <code>kerb:height</code> va en metros con
        punto (15 cm = 0.15). Si dice más de 1 m, casi seguro se escribió en
        centímetros.
      </li>
    </ul>
    <h3>Aceras</h3>
    <ul>
      <li>
        <b>sidewalk=none</b> ya no se usa: el valor es <code>sidewalk=no</code>.
      </li>
    </ul>
    <p>
      Nivel 2: error de etiqueta, se corrige desde el computador. Nivel 3: falta
      un dato, hay que ir a mirar.
    </p>

    <h2>Más</h2>
    <ul>
      <li><router-link to="byuser">Avisos por usuario</router-link></li>
      <li>
        <router-link to="issues/false-positive">Falsos positivos</router-link>
      </li>
      <li>
        <a href="https://wiki.openstreetmap.org/wiki/ES:Osmose">Ayuda en la wiki de OSM</a>
      </li>
      <li>
        <a href="https://osmose.openstreetmap.fr/">Osmose mundial</a>
      </li>
    </ul>

    <p class="ac3-pie">
      Operado por AC3, capítulo de OpenStreetMap en Colombia, con el software
      libre <a href="https://github.com/osmose-qa">Osmose</a>. Datos ©
      colaboradores de OpenStreetMap (ODbL). 
    </p>
  </div>
</template>

<script lang="ts">
import Vue from 'vue'

export default Vue.extend({
  mounted(): void {
    document.title = 'Osmose Colombia · AC3'
  },
})
</script>

<style scoped>
.ac3-portada {
  max-width: 720px;
  margin: 2em auto;
  padding: 0 1em;
  font-family: sans-serif;
  line-height: 1.5;
}
.ac3-logo {
  display: block;
  width: auto;
  max-width: 100%;
  height: 80px;
  margin: 0 auto 1em;
}
.ac3-portada h1 {
  text-align: center;
}
.ac3-lead {
  font-size: 1.15em;
  text-align: center;
}
.ac3-portada p:has(.ac3-boton) {
  text-align: center;
}
.ac3-boton {
  display: inline-block;
  padding: 0.6em 1.4em;
  background: #2c7a3f;
  color: #fff !important;
  border-radius: 6px;
  text-decoration: none;
  font-weight: bold;
}
.ac3-pie {
  margin-top: 2em;
  font-size: 0.85em;
  color: #555;
}
</style>
