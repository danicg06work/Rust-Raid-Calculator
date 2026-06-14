<script setup>
import { computed, ref } from 'vue'

const makeThumb = (label, bg, accent) => {
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="320" height="190" viewBox="0 0 320 190"><defs><linearGradient id="g" x1="0" x2="1" y1="0" y2="1"><stop stop-color="${bg}"/><stop offset="1" stop-color="#0e1618"/></linearGradient></defs><rect width="320" height="190" fill="url(#g)" rx="18"/><circle cx="262" cy="58" r="40" fill="${accent}" fill-opacity="0.28"/><rect x="26" y="34" width="94" height="94" rx="16" fill="#0a0f11" fill-opacity="0.72"/><path d="M52 103V61h42v42H52z" fill="${accent}" fill-opacity="0.85"/><text x="28" y="157" fill="#f5f7f8" font-size="18" font-family="Chakra Petch, Arial">${label}</text></svg>`
  return `data:image/svg+xml;utf8,${encodeURIComponent(svg)}`
}

const structures = [
  {
    id: 'wood-door',
    name: 'Wood Door',
    type: 'Door',
    tier: 'Wood',
    hp: 200,
    image: makeThumb('WOOD DOOR', '#5e3d24', '#f7ba57'),
    methods: [
      { id: 'satchel', label: 'Satchel Charge', amount: 1, sulfur: 480 },
      { id: 'beancan', label: 'Beancan Grenade', amount: 4, sulfur: 480 },
      { id: 'explo', label: 'Explosive Ammo', amount: 19, sulfur: 475 },
    ],
  },
  {
    id: 'sheet-door',
    name: 'Sheet Metal Door',
    type: 'Door',
    tier: 'Metal',
    hp: 250,
    image: makeThumb('SHEET DOOR', '#4f6770', '#79d7ff'),
    methods: [
      { id: 'c4', label: 'Timed Explosive Charge (C4)', amount: 1, sulfur: 2200 },
      { id: 'satchel', label: 'Satchel Charge', amount: 4, sulfur: 1920 },
      { id: 'rocket', label: 'Rocket', amount: 2, sulfur: 2800 },
      { id: 'explo', label: 'Explosive Ammo', amount: 63, sulfur: 1575 },
    ],
  },
  {
    id: 'garage-door',
    name: 'Garage Door',
    type: 'Door',
    tier: 'Metal',
    hp: 600,
    image: makeThumb('GARAGE DOOR', '#3a4a54', '#78ffd4'),
    methods: [
      { id: 'c4', label: 'Timed Explosive Charge (C4)', amount: 2, sulfur: 4400 },
      { id: 'satchel', label: 'Satchel Charge', amount: 9, sulfur: 4320 },
      { id: 'rocket', label: 'Rocket', amount: 9, sulfur: 12600 },
      { id: 'explo', label: 'Explosive Ammo', amount: 150, sulfur: 3750 },
    ],
  },
  {
    id: 'armored-door',
    name: 'Armored Door',
    type: 'Door',
    tier: 'Armored',
    hp: 800,
    image: makeThumb('ARMORED DOOR', '#5a5464', '#d2b3ff'),
    methods: [
      { id: 'c4', label: 'Timed Explosive Charge (C4)', amount: 3, sulfur: 6600 },
      { id: 'satchel', label: 'Satchel Charge', amount: 12, sulfur: 5760 },
      { id: 'rocket', label: 'Rocket', amount: 15, sulfur: 21000 },
      { id: 'explo', label: 'Explosive Ammo', amount: 200, sulfur: 5000 },
    ],
  },
  {
    id: 'stone-wall',
    name: 'Stone Wall',
    type: 'Wall',
    tier: 'Stone',
    hp: 500,
    image: makeThumb('STONE WALL', '#5a5f66', '#b9d6ff'),
    methods: [
      { id: 'c4', label: 'Timed Explosive Charge (C4)', amount: 2, sulfur: 4400 },
      { id: 'satchel', label: 'Satchel Charge', amount: 10, sulfur: 4800 },
      { id: 'rocket', label: 'Rocket', amount: 4, sulfur: 5600 },
      { id: 'explo', label: 'Explosive Ammo', amount: 185, sulfur: 4625 },
    ],
  },
  {
    id: 'metal-wall',
    name: 'Sheet Metal Wall',
    type: 'Wall',
    tier: 'Metal',
    hp: 1000,
    image: makeThumb('METAL WALL', '#49616f', '#95ceff'),
    methods: [
      { id: 'c4', label: 'Timed Explosive Charge (C4)', amount: 4, sulfur: 8800 },
      { id: 'satchel', label: 'Satchel Charge', amount: 23, sulfur: 11040 },
      { id: 'rocket', label: 'Rocket', amount: 8, sulfur: 11200 },
      { id: 'explo', label: 'Explosive Ammo', amount: 400, sulfur: 10000 },
    ],
  },
  {
    id: 'armored-wall',
    name: 'Armored Wall',
    type: 'Wall',
    tier: 'Armored',
    hp: 2000,
    image: makeThumb('ARMORED WALL', '#4a4e59', '#d8c3ff'),
    methods: [
      { id: 'c4', label: 'Timed Explosive Charge (C4)', amount: 8, sulfur: 17600 },
      { id: 'satchel', label: 'Satchel Charge', amount: 46, sulfur: 22080 },
      { id: 'rocket', label: 'Rocket', amount: 15, sulfur: 21000 },
      { id: 'explo', label: 'Explosive Ammo', amount: 799, sulfur: 19975 },
    ],
  },
  {
    id: 'external-stone-wall',
    name: 'High External Stone Wall',
    type: 'External',
    tier: 'Stone',
    hp: 500,
    image: makeThumb('HIGH EXT WALL', '#4d5b65', '#b2ffed'),
    methods: [
      { id: 'c4', label: 'Timed Explosive Charge (C4)', amount: 2, sulfur: 4400 },
      { id: 'satchel', label: 'Satchel Charge', amount: 10, sulfur: 4800 },
      { id: 'rocket', label: 'Rocket', amount: 4, sulfur: 5600 },
      { id: 'explo', label: 'Explosive Ammo', amount: 185, sulfur: 4625 },
    ],
  },
]

const selectedStructureId = ref(structures[1].id)
const selectedMethodId = ref('auto')
const selectedQty = ref(1)
const plannerRows = ref([])
const activeSection = ref('raid')

const buildForm = ref({
  title: '',
  author: '',
  videoUrl: '',
  notes: '',
})

const buildPosts = ref([
  {
    id: crypto.randomUUID(),
    title: '2x2 Starter to Honeycomb',
    author: 'ShadowBuilder',
    videoUrl: 'https://www.youtube.com/watch?v=dQw4w9WgXcQ',
    notes: 'Build progresiva para wipe temprano, barata y rapida de cerrar.',
  },
])

const selectedStructure = computed(() => structures.find((s) => s.id === selectedStructureId.value) ?? structures[0])
const methodOptions = computed(() => selectedStructure.value.methods)

const recommendedMethod = computed(() => {
  return [...methodOptions.value].sort((a, b) => a.sulfur - b.sulfur)[0]
})

const effectiveMethod = computed(() => {
  if (selectedMethodId.value === 'auto') {
    return recommendedMethod.value
  }
  return methodOptions.value.find((m) => m.id === selectedMethodId.value) ?? recommendedMethod.value
})

const preview = computed(() => {
  const qty = Math.max(1, Number(selectedQty.value) || 1)
  return {
    qty,
    explosives: effectiveMethod.value.amount * qty,
    sulfur: effectiveMethod.value.sulfur * qty,
  }
})

const grandTotal = computed(() => {
  return plannerRows.value.reduce(
    (acc, row) => {
      acc.explosives += row.totalExplosives
      acc.sulfur += row.totalSulfur
      return acc
    },
    { explosives: 0, sulfur: 0 },
  )
})

const addTarget = () => {
  const structure = selectedStructure.value
  const method = effectiveMethod.value
  const qty = Math.max(1, Number(selectedQty.value) || 1)
  plannerRows.value.push({
    uid: crypto.randomUUID(),
    structureId: structure.id,
    structureName: structure.name,
    structureImage: structure.image,
    methodLabel: method.label,
    explosivesEach: method.amount,
    sulfurEach: method.sulfur,
    qty,
    totalExplosives: method.amount * qty,
    totalSulfur: method.sulfur * qty,
  })
}

const removeRow = (uid) => {
  plannerRows.value = plannerRows.value.filter((row) => row.uid !== uid)
}

const clearAll = () => {
  plannerRows.value = []
}

const changeStructure = (id) => {
  selectedStructureId.value = id
  selectedMethodId.value = 'auto'
}

const submitBuild = () => {
  const title = buildForm.value.title.trim()
  const author = buildForm.value.author.trim()
  const videoUrl = buildForm.value.videoUrl.trim()

  if (!title || !author || !videoUrl) {
    return
  }

  buildPosts.value.unshift({
    id: crypto.randomUUID(),
    title,
    author,
    videoUrl,
    notes: buildForm.value.notes.trim(),
  })

  buildForm.value = {
    title: '',
    author: '',
    videoUrl: '',
    notes: '',
  }
}
</script>

<template>
  <main class="page">
    <header class="container top-menu">
      <button
        type="button"
        class="menu-btn"
        :class="{ active: activeSection === 'raid' }"
        @click="activeSection = 'raid'"
      >
        Raid Calculator
      </button>
      <button
        type="button"
        class="menu-btn"
        :class="{ active: activeSection === 'builds' }"
        @click="activeSection = 'builds'"
      >
        Recomendador de Builds
      </button>
    </header>

    <section class="container hero">
      <p class="eyebrow">ShadowRaid Rust</p>
      <h1 v-if="activeSection === 'raid'">Rust Raid Calculator & Sulfur Planner</h1>
      <h1 v-else>Rust Build Recommender & Video Hub</h1>
      <p v-if="activeSection === 'raid'">
        Selecciona estructura, elige con que la raideas, indica cantidad y anadela a la tabla. El sistema te sugiere el
        metodo recomendado por sulfur para cada estructura.
      </p>
      <p v-else>
        Comparte tus builds de Rust con una descripcion y enlace a video. Esta seccion es la base para que la comunidad
        suba y recomiende disenos.
      </p>
    </section>

    <template v-if="activeSection === 'raid'">
      <section class="container grid">
        <article class="card configurator">
          <h2>Configurar objetivo</h2>

          <div class="structure-preview">
            <img :src="selectedStructure.image" :alt="selectedStructure.name" />
            <div>
              <h3>{{ selectedStructure.name }}</h3>
              <p>{{ selectedStructure.type }} · {{ selectedStructure.tier }} · {{ selectedStructure.hp }} HP</p>
            </div>
          </div>

          <label for="structure" class="label">Estructura</label>
          <select id="structure" v-model="selectedStructureId" class="input">
            <option v-for="item in structures" :key="item.id" :value="item.id">
              {{ item.name }} ({{ item.tier }})
            </option>
          </select>

          <div class="methods-block">
            <div class="methods-head">
              <span>Metodos disponibles</span>
              <span class="recommended">Recomendado: {{ recommendedMethod.label }}</span>
            </div>
            <div class="chips">
              <button
                type="button"
                class="chip"
                :class="{ active: selectedMethodId === 'auto' }"
                @click="selectedMethodId = 'auto'"
              >
                Auto
              </button>
              <button
                v-for="method in methodOptions"
                :key="method.id"
                type="button"
                class="chip"
                :class="{ active: selectedMethodId === method.id }"
                @click="selectedMethodId = method.id"
              >
                {{ method.label }} · {{ method.amount }} · {{ method.sulfur }} sulfur
              </button>
            </div>
          </div>

          <label for="qty" class="label">Cantidad</label>
          <input id="qty" v-model.number="selectedQty" class="input" type="number" min="1" step="1" />

          <div class="preview-row">
            <div>
              <span class="key">Coste previo</span>
              <strong>{{ preview.explosives }} explosivos</strong>
            </div>
            <div>
              <span class="key">Sulfur</span>
              <strong>{{ preview.sulfur.toLocaleString() }}</strong>
            </div>
          </div>

          <button class="btn-add" type="button" @click="addTarget">Anadir a la tabla</button>
        </article>

        <article class="card right-col">
          <h2>Estructuras rapidas</h2>
          <div class="quick-grid">
            <button
              v-for="item in structures"
              :key="item.id"
              class="quick"
              :class="{ active: item.id === selectedStructureId }"
              type="button"
              @click="changeStructure(item.id)"
            >
              <img :src="item.image" :alt="item.name" />
              <span>{{ item.name }}</span>
            </button>
          </div>
        </article>
      </section>

      <section class="container table-wrap">
        <div class="table-head">
          <h2>Raid plan</h2>
          <button class="btn-clear" type="button" @click="clearAll" :disabled="plannerRows.length === 0">Limpiar</button>
        </div>

        <div class="table-scroll">
          <table>
            <thead>
              <tr>
                <th>Objetivo</th>
                <th>Metodo</th>
                <th>Cantidad</th>
                <th>Explosivos</th>
                <th>Sulfur</th>
                <th></th>
              </tr>
            </thead>
            <tbody>
              <tr v-if="plannerRows.length === 0">
                <td colspan="6" class="empty">Aun no has anadido objetivos.</td>
              </tr>
              <tr v-for="row in plannerRows" :key="row.uid">
                <td>
                  <div class="target-cell">
                    <img :src="row.structureImage" :alt="row.structureName" />
                    <span>{{ row.structureName }}</span>
                  </div>
                </td>
                <td>{{ row.methodLabel }}</td>
                <td>{{ row.qty }}</td>
                <td>{{ row.totalExplosives }}</td>
                <td>{{ row.totalSulfur.toLocaleString() }}</td>
                <td><button class="btn-del" type="button" @click="removeRow(row.uid)">Quitar</button></td>
              </tr>
            </tbody>
          </table>
        </div>

        <div class="totals">
          <div>
            <span>Total explosivos</span>
            <strong>{{ grandTotal.explosives }}</strong>
          </div>
          <div>
            <span>Total sulfur</span>
            <strong>{{ grandTotal.sulfur.toLocaleString() }}</strong>
          </div>
        </div>
      </section>
    </template>

    <section v-else class="container build-layout">
      <article class="card">
        <h2>Subir Build</h2>

        <label for="build-title" class="label">Nombre del build</label>
        <input id="build-title" v-model="buildForm.title" class="input" type="text" placeholder="Ej: 2x2 bunker duo" />

        <label for="build-author" class="label">Autor</label>
        <input id="build-author" v-model="buildForm.author" class="input" type="text" placeholder="Tu nombre" />

        <label for="build-video" class="label">Enlace del video</label>
        <input id="build-video" v-model="buildForm.videoUrl" class="input" type="url" placeholder="https://..." />

        <label for="build-notes" class="label">Notas</label>
        <textarea
          id="build-notes"
          v-model="buildForm.notes"
          class="input notes"
          rows="4"
          placeholder="Materiales, coste aproximado, para duo/trio, etc."
        ></textarea>

        <button class="btn-add" type="button" @click="submitBuild">Publicar build</button>
      </article>

      <article class="card">
        <h2>Builds de la comunidad</h2>
        <div v-if="buildPosts.length === 0" class="empty-builds">Todavia no hay builds publicados.</div>

        <div v-else class="build-list">
          <article v-for="build in buildPosts" :key="build.id" class="build-item">
            <h3>{{ build.title }}</h3>
            <p class="build-meta">Por {{ build.author }}</p>
            <p v-if="build.notes" class="build-notes">{{ build.notes }}</p>
            <a class="build-link" :href="build.videoUrl" target="_blank" rel="noopener noreferrer">
              Ver video del build
            </a>
          </article>
        </div>
      </article>
    </section>
  </main>
</template>
