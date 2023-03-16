<template>
  <div class="text-center">
    <!--  Title information  -->
    <h1 class="search-title">
      Find Movie In MARSEE
    </h1>
    <!--  Form  -->
    <el-form :model="form">
      <el-form-item>
        <el-input class="search-input" size="large" v-model="searchMessage" placeholder="Search your interest movie"/>
      </el-form-item>
      <router-link to="searchDetail">
        <el-button class="search-button" type="primary" color="#1d1d1d" @click="onSubmit">Search</el-button>
      </router-link>
    </el-form>

  </div>
</template>

<script>

export default {
  data() {
    return {
      searchMessage: "",
    };
  },

  methods: {
    onSubmit() {
      console.log(this.searchMessage);

    },
  },
};


</script>

<style lang="less" scoped>
// Import the fonts from Google
@import url('https://fonts.googleapis.com/css2?family=Raleway');
@import url('https://fonts.googleapis.com/css2?family=Orbitron');

* {
  margin: 0;
  font-family: "Raleway", "sans-serif";

}

.search-title {
  font-size: 50px;
  font-weight: bold;
  color: #dd5239;
  font-family: "Orbitron", "sans-serif";
  margin-top: 6%;
}

.search-input {
  width: 40%;
  margin: 3% 30%;
  border-width: 2px;
  border-color: #dd5239;

}

.search-button {
  width: 140px;
  height: 40px;
  font-size: 20px;
  margin-right: 40%;
  margin-left: 40%;
  border-width: 2px;
  border-color: #dd5239;
  font-family: "Orbitron", "sans-serif";
}

</style>