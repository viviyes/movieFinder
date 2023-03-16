<template>
  <div class="title">
    Here show your Banned List
  </div>

  <!-- Each Page for 7 Items-->
  <div class="each-line">
    <el-row>
      <el-col :span="6">
        <el-switch class="first-switch" active-text="Banned"
                   inactive-text="Not Banned" inline-prompt v-model="value1" active-color="#ff4949"
                   inactive-color="#000000"></el-switch>
      </el-col>
      <!--  Change link at here  -->
      <router-link to="movieDetail">
        <el-col>
          <div class="first-line">Batman</div>
        </el-col>
      </router-link>
    </el-row>
  </div>

  <div class="each-line">
    <el-row>
      <el-col :span="6">
        <el-switch class="first-switch" active-text="Banned"
                   inactive-text="Not Banned" inline-prompt v-model="value2" active-color="#ff4949"
                   inactive-color="#000000"></el-switch>
      </el-col>
      <!--  Change link at here  -->
      <router-link to="movieDetail">
        <el-col>
          <div class="first-line">Super Man</div>
        </el-col>
      </router-link>
    </el-row>
  </div>

  <div class="each-line">
    <el-row>
      <el-col :span="6">
        <el-switch class="first-switch" active-text="Banned"
                   inactive-text="Not Banned" inline-prompt v-model="value3" active-color="#ff4949"
                   inactive-color="#000000"></el-switch>
      </el-col>
      <!--  Change link at here  -->
      <router-link to="movieDetail">
        <el-col>
          <div class="first-line">Batman 5</div>
        </el-col>
      </router-link>
    </el-row>
  </div>

  <div class="each-line">
    <el-row>
      <el-col :span="6">
        <el-switch class="first-switch" active-text="Banned"
                   inactive-text="Not Banned" inline-prompt v-model="value4" active-color="#ff4949"
                   inactive-color="#000000"></el-switch>
      </el-col>
      <!--  Change link at here  -->
      <router-link to="movieDetail">
        <el-col>
          <div class="first-line">Batman 3</div>
        </el-col>
      </router-link>
    </el-row>
  </div>

  <div class="each-line">
    <el-row>
      <el-col :span="6">
        <el-switch class="first-switch" active-text="Banned"
                   inactive-text="Not Banned" inline-prompt v-model="value5" active-color="#ff4949"
                   inactive-color="#000000"></el-switch>
      </el-col>
      <!--  Change link at here  -->
      <router-link to="movieDetail">
        <el-col>
          <div class="first-line">Batman 2</div>
        </el-col>
      </router-link>
    </el-row>
  </div>


  <div class="each-line">
    <el-row>
      <el-col :span="6">
        <el-switch class="first-switch" active-text="Banned"
                   inactive-text="Not Banned" inline-prompt v-model="value6" active-color="#ff4949"
                   inactive-color="#000000"></el-switch>
      </el-col>
      <!--  Change link at here  -->
      <router-link to="movieDetail">
        <el-col>
          <div class="first-line">Batman 5</div>
        </el-col>
      </router-link>
    </el-row>
  </div>


  <div class="each-line">
    <el-row>
      <el-col :span="6">
        <el-switch class="first-switch" active-text="Banned"
                   inactive-text="Not Banned" inline-prompt v-model="value7" active-color="#ff4949"
                   inactive-color="#000000"></el-switch>
      </el-col>
      <!--  Change link at here  -->
      <router-link to="movieDetail">
        <el-col>
          <div class="first-line">Batman 6</div>
        </el-col>
      </router-link>
    </el-row>
  </div>

  <!-- Change the page number at here -->
  <div class="pagination">
    <el-pagination background layout="prev, pager, next" :total="70"/>
  </div>

</template>


<script>
export default {

  // Get the like boolean data from here
  data() {
    return {
      value1: true,
      value2: true,
      value3: true,
      value4: true,
      value5: true,
      value6: true,
      value7: true,
    }
  },
}
</script>

<style scoped>

.pagination {
  margin-top: 80px;
  margin-left: 25%;
  margin-right: 25%;

}

.title {
  margin-right: 30%;
  padding-top: 6%;
  font-size: 30px;
  font-family: "Raleway", "sans-serif";
  color: #c6c6cd;
}

.first-switch {
  float: left;
  margin-top: 50px;
}

.first-line {
  float: left;
  margin-top: 55px;
  font-size: 15px;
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