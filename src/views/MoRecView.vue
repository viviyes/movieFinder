<template>
  <div>
    <InTheater></InTheater>
  </div>
</template>

<script>
import {defineAsyncComponent} from 'vue'

const InTheater = defineAsyncComponent(() =>
  import('../components/MovieReco/InTheater.vue')
)
export default {
  name: 'MoRecoView',
  components: {
    InTheater,
  },
}
</script>

<style lang="less" scoped>
</style>