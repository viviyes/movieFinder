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
  import('../components/MovieReco/CarouselCom.vue')
)
const InTheater = defineAsyncComponent(() =>
  import('../components/MovieReco/InTheater.vue')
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

