<template>
  <div class="home">
    <CarouselCom></CarouselCom>
    <InTheater></InTheater>
  </div>
</template>

<script>
// @ is an alias to /src
import {defineAsyncComponent} from 'vue'

// const router = useRouter()

const CarouselCom = defineAsyncComponent(() =>
  import('../components/HomePage/CarouselCom.vue')
)
const InTheater = defineAsyncComponent(() =>
  import('../components/HomePage/InTheater.vue')
)

// import HotmovCom from '../components/HotMovies/HotmovCom.vue'
// import CarouselCom from '../components/HotMovies/CarouselCom.vue'
export default {
  name: 'Home',
  components: {
    CarouselCom,
    InTheater
},
}
</script>

