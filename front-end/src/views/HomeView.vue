<template>
  <div class="home">
    <CarouselCom></CarouselCom>
    <InTheater></InTheater>
  </div>
</template>

<script>
// @ is an alias to /src
import {defineAsyncComponent} from 'vue'

const CarouselCom = defineAsyncComponent(() =>
  import('../components/HomePage/CarouselCom.vue')
)
const InTheater = defineAsyncComponent(() =>
  import('../components/HomePage/InTheater.vue')
)

export default {
  name: 'Home',
  components: {
    CarouselCom,
    InTheater
},
}
</script>

