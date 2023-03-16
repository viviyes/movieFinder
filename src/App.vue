<template>
  <div class="home-1080">
    <SidebarCom></SidebarCom>
    <router-view />
  </div>
</template>

<script>
import SidebarCom from './components/SideBar/SidebarCom.vue'

export default {
  components: {
    SidebarCom,
  },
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
  min-height: 1500px;
  min-width: 970px;
  margin-left: 110px;
  z-index: 3;
}
</style>
