<template>
  <div class="home-1080">
    <SidebarCom></SidebarCom>
    <router-view :key="route.fullPath"></router-view>
  </div>
</template>

<script>
import SidebarCom from './components/SideBar/SidebarCom.vue'
import {useRoute} from 'vue-router'

export default {
  components: {
    SidebarCom,
  },
  setup() {
    const route = useRoute()
    return {
      route
    };
  }
}
</script>

<style lang="less">
#app {
  font-family: Avenir, Helvetica, Arial, sans-serif;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
  // text-align: center;
  color: #2c3e50;
}
.home-1080 {
  background-color: #202020;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  min-height: 1200px;
  min-width: 970px;
  margin-left: 110px;
  z-index: 3;
}

</style>


