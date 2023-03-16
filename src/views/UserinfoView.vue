<template>

  <div class="background">
    <div class="image-mars">
      <img class="image-detail" src="../static/UserSideBar/MarsBackground.png">
      <div class="user">
        <img class="image-detail" width="200" src="../static/UserSideBar/user.png">
        <div class="user-name">
          User Name
        </div>

      </div>
    </div>
    <div class="views">
      <UserSideBar></UserSideBar>
      <div class="child">
        <router-view/>
      </div>
    </div>


  </div>




</template>

<script>
import UserSideBar from '../components/UserSideBar/UserSideBar'

export default {
  components: {
    UserSideBar,
  },
}
</script>

<style lang="less" scoped>

@import url('https://fonts.googleapis.com/css2?family=Raleway');
.image-mars{
  width: 100%;
}
.views{
  margin-top: 16%;
}
.user{

  width: 6%;
  margin-top: -25%;
  margin-left: 47.5%;
}

.background {
  margin-top: 2%;
  margin-left: 10%;
  width: 80%;
}

.user-name{
  height: 100%;
  font-size: 10px;
  font-weight: bold;
  color: white;
  font-family: "Orbitron", "sans-serif";
}
.image-detail {
  width: 100%;
  margin-bottom: 3%;
}

.child{
  margin-top: -1080px;
  margin-left: 33%;
  width: 67%;
  height: 1080px;
  background-color: #3d3f41;
}
</style>