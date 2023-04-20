<template>
  <div class="PopularmovCom">
    <h3 class="text-5xl text-opacity-95 font-bold mt-16 mb-5 ml-2 float-left">In Theater</h3>
    <div class="clear-left"></div>
    <div class="my-moviepart m-auto flex-auto grid grid-cols-1 sm:grid-cols-4 gap-4">
      <!-- The movie item part -->
      <div class="movie-item" v-for="(movie,index) in apiList" :key="index">
        <div class="text-white" @click="toDetail(movie.id)">
          <img :src="movie.image" class="hover:opacity-75 transition ease-in-out" alt />
          <span class="text-4xl mx-3 my-2.5 float-left my-movtitle">{{movie.title}}</span>
          <span class="text-3xl mx-3 my-2.5 mr-5 float-right text-yellow-400">{{movie.imDbRating}}</span>
        </div>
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
      showLoading()

      axios
        .get('https://imdb-api.com/en/API/InTheaters/k_4zq1ilzi')
        .then((result) => {
          console.log('This is the result of InTheater api', result)

          console.log('reslut', result.data.items)
           hideLoading()

          result.data.items.forEach((element) => {
            apiList.value.push(element)
          })
          console.log('api', apiList)
        })
    })

    const router = useRouter()
    function toDetail(id) {
      console.log('loggggg', id)
      router.push({
        name: 'movdetail',
        params: { id: id },
      })
    }
    return {
      apiList,
      toDetail,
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
.my-moviepart {
  width: 100%;
}
img {
  height: 430px;
  width: 100%;
}
.my-movtitle {
  width: 70%;
  overflow: hidden;
  display: -webkit-box;
  -webkit-box-orient: vertical;
  -webkit-line-clamp: 2;
}
</style>