<template>
  <div class="home">
    <div class="right-container">
      <div class="block text-center">
        <!-- <span class="demonstration">Switch when indicator is hovered (default)</span> -->
        <el-carousel height="500px">
          <!-- <div class="casousel-mask"></div> -->
          <el-carousel-item v-for="item in 4" :key="item">
            <h3 class="small justify-center" text="2xl">{{ item }}</h3>
          </el-carousel-item>
        </el-carousel>
      </div>
    </div>
  </div>
</template>

<script>
// @ is an alias to /src

export default {}
</script>


<style lang="less" scoped>
.right-container {
  position: relative;
}
.casousel-mask {
  position: absolute;
  top: 0;
  right: 0;
  width: 100%;
  height: 500px;
  // background-color: pink;
  z-index: 999;
  background: linear-gradient(
    to right,
    rgb(0, 0, 0, 1),
    rgba(255, 253, 253, 0),
    // rgba(0, 0, 0, 1)
  );
}
.demonstration {
  color: var(--el-text-color-secondary);
}

.el-carousel__item h3 {
  color: #475669;
  opacity: 0.75;
  line-height: 150px;
  margin: 0;
  text-align: center;
}

.el-carousel__item:nth-child(2n) {
  background-color: #99a9bf;
}

.el-carousel__item:nth-child(2n + 1) {
  background-color: #d3dce6;
}
</style>