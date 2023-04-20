<template>
  <div class="movrecom">
    <!-- nav bar start -->
    <div class="text-5xl text-white text-center my-nav">
      <ul class="my-nav-ul">
        <li>
          <router-link to="/top250TVs" active-class="active-link">Top 250 TVs</router-link>
        </li>
        <li>
          <router-link to="/top250movies" active-class="active-link">Top 250 Movies</router-link>
        </li>
        <li>
          <router-link to="/inTheater" active-class="active-link">Comming Soon</router-link>
        </li>
        <li>
          <router-link to="/moreChoice" active-class="active-link">More Choice</router-link>
        </li>
      </ul>
    </div>
    <!-- nav bar end -->
  </div>
  <router-view></router-view>
</template>

<script>
import { ref } from 'vue'

export default {
  name: 'MoRecoView',
  components: {
    // InTheater,
  },

  setup() {
    const generList = [
      { name: 'Adventure' },
      { name: 'Animation' },
      { name: 'Comedy' },
      { name: 'Crime' },
      { name: 'Documentary' },
      { name: 'Drama' },
      { name: 'History' },
      { name: 'Horror' },
      { name: 'Mystery' },
      { name: 'Romance' },
      { name: 'Sport' },
      { name: 'Thriller' },
      { name: 'War' },
    ]
    const regionList = [
      { name: 'Australia' },
      { name: 'America' },
      { name: 'Britain' },
      { name: 'Canada' },
      { name: 'China' },
      { name: 'France' },
      { name: 'Germany' },
      { name: 'India' },
      { name: 'Italy' },
      { name: 'Japan' },
      { name: 'Korea' },
      { name: 'Spain' },
      { name: 'Thailand' },
    ]
    const yearList = [
      { name: '2023' },
      { name: '2022' },
      { name: '2021' },
      { name: '2020' },
      { name: '2019' },
      { name: '2018' },
      { name: '2017' },
      { name: '2016' },
      { name: '2015' },
      { name: '2014' },
      { name: '2013' },
      { name: '2012' },
      { name: '2011' },
      { name: '2010' },
    ]
    const isactive1 = ref(-1)
    const isactive2 = ref(-1)
    const isactive3 = ref(-1)
    const generSelect = (res, index) => {
      console.log('generSelect',res)
      isactive1.value = index


    }
    const regionSelect = (res, index) => {
      console.log(res, index)
      isactive2.value = index
    }
    const yearSelect = (res, index) => {
      console.log(res, index)
      isactive3.value = index
    }
    return {
      generList,
      regionList,
      yearList,
      generSelect,
      regionSelect,
      yearSelect,
      isactive1,
      isactive2,
      isactive3,
    }
  },
}
</script>

<style lang="less" scoped>
li {
  display: inline-block;
}
// nav part start
.movrecom {
  width: 1200px;
  margin: auto;
  margin-top: 50px;
  margin-bottom: 0;
  background-color: #25252a;
  padding-left: 30px;
  padding-right: 30px;
  border-radius: 10px;
}
.my-nav {
  font-weight: 600;
}
.my-nav::v-deep::after {
  content: '';
  display: block;
  height: 5px;
  background-color: #32323b;
}
.my-nav-ul li {
  margin: 20px;
}
.my-nav-ul li:hover {
  color: #f53812;
}
.active-link {
  color: #f53812;
  // border-bottom: 1px solid red;
}
// nav part end
</style>