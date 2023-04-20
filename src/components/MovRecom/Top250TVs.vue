<template>
  <div class="PopularmovCom">
    <!-- <h3 class="text-5xl text-opacity-95 font-bold mt-16 mb-5 ml-2 float-left">In Theater</h3> -->
    <div class="clear-left"></div>
    <div class="m-auto flex-auto grid grid-cols-1 sm:grid-cols-4 gap-4">
      <!-- The movie item part -->
      <div class="movie-item" v-for="movie in apiList" :key="movie.id">
        <!-- <router-link to="`/movdetail?id=${movie.id}`" > -->
        <div class="text-white" @click="toTVDetail(movie.id)">
          <img :src="movie.image" class="hover:opacity-75 transition ease-in-out" alt />
          <span class="text-4xl mx-3 my-2.5 float-left my-movtitle">{{movie.title}}</span>
          <span class="text-3xl mx-3 my-2.5 mr-10 float-right text-yellow-400">{{movie.imDbRating}}</span>
        </div>
        <!-- </router-link> -->
      </div>
    </div>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import axios from 'axios'
import { useRouter } from 'vue-router'
import { showLoading, hideLoading } from '../../loading';


export default {
  name: 'PopularmovCom',
  setup() {
    const apiList = ref([])

    onMounted(() => {
      showLoading();
      axios
        .get('https://imdb-api.com/en/API/Top250TVs/k_4zq1ilzi')
        .then((result) => {
          hideLoading();
          apiList.value.id = result.data.id
          apiList.value.image = result.data.image
          apiList.value.title = result.data.title
          apiList.value.imDbRating = result.data.imDbRating

          console.log('reslut', result.data.items)
          result.data.items.forEach((element) => {
            apiList.value.push(element)
          })
          console.log('api', apiList)
        })
    })
    const router = useRouter()
    function toTVDetail(id) {
      console.log('loggggg', id)
      router.push({
        name: 'tvdetail',
        params: { id: id },
      })
    }
    return {
      apiList,
      toTVDetail,
    }
  },
}
</script>

<style lang="less" scoped>
.PopularmovCom {
  color: #edaa54;
  width: 1200px;
  margin: auto;
}
img {
  height: 430px;
  width: 280px;
}
.my-movtitle {
  width: 70%;
  overflow: hidden; /* 隐藏容器溢出内容 */
  display: -webkit-box; /* 将容器设置为块级弹性容器 */
  -webkit-box-orient: vertical; /* 设置块级容器的方向为垂直方向 */
  -webkit-line-clamp: 2; /* 显示两行文本 */
}
</style>