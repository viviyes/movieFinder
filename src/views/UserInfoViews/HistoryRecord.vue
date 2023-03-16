<template>
  <div class="title">
    Here show your history Record
  </div>

  <div class="each-line">
    <!--  Change link at here  -->
    <router-link to="movieDetail">
      <el-row>
        <el-col :span="10">
          <div class="first-line">Batman</div>
        </el-col>
        <el-col :span="6">
          <div class="first-line">2023/2/2 13:20</div>
        </el-col>
      </el-row>
    </router-link>
  </div>
  <div class="each-line">
    <router-link to="movieDetail">
      <el-row>
        <el-col :span="10">
          <div class="other-line">CREED 3</div>
        </el-col>
        <el-col :span="6">
          <div class="other-line">2023/2/22 13:20</div>
        </el-col>
      </el-row>
    </router-link>
  </div>

  <div class="each-line">
    <router-link to="movieDetail">
      <el-row>
        <el-col :span="10">
          <div class="other-line">Super man</div>
        </el-col>
        <el-col :span="6">
          <div class="other-line">2023/2/2 12:20</div>
        </el-col>
      </el-row>
    </router-link>
  </div>

  <div class="each-line">
    <router-link to="movieDetail">
      <el-row>
        <el-col :span="10">
          <div class="other-line">Magic</div>
        </el-col>
        <el-col :span="6">
          <div class="other-line">2023/3/22 1:20</div>
        </el-col>
      </el-row>
    </router-link>
  </div>

  <div class="each-line">
    <router-link to="movieDetail">
      <el-row>
        <el-col :span="10">
          <div class="other-line">Mad MAX</div>
        </el-col>
        <el-col :span="6">
          <div class="other-line">2023/2/12 3:10</div>
        </el-col>
      </el-row>
    </router-link>
  </div>
</template>

<script>

</script>

<style scoped>
.title {
  margin-right: 30%;
  padding-top: 6%;
  font-size: 30px;
  font-family: "Raleway", "sans-serif";
  color: #c6c6cd;
}

.first-line {
  float: left;
  margin-top: 55px;
  font-size: 12px;
  font-family: "Raleway", "sans-serif";
  color: #c6c6cd;
}

.other-line {
  float: left;
  margin-top: 30px;
  font-size: 12px;
  font-family: "Raleway", "sans-serif";
  color: #c6c6cd;
}

.each-line {

  border-bottom-width: 1px;
  border-bottom-style: solid;
  border-bottom-color: #dd5239;
  width: 80%;
  margin-left: 10%;
}
</style>