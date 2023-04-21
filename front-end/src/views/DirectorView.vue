<template>
  <div class="my-dirParent w-11/12">
    <!-- Basic info of the director -->
    <div class="flex relative">
      <img :src="directorList.image" alt class="rounded-2xl my-imgheight" />
      <div class="ml-20">
        <!-- director name -->
        <h1 class="text-8xl font-semibold">{{directorList.name}}</h1>
        <!-- director role -->
        <div class="text-4xl mt-20 ml-16 flex items-center">
          <span class="text-gray-500 mr-5">Role:</span>
          <span>{{directorList.role}}</span>
        </div>
        <!-- director height -->
        <div class="text-4xl mt-5 ml-8 flex items-center">
          <span class="text-gray-500 mr-3">Height:</span>
          <span>{{directorList.height}}</span>
        </div>
        <!-- director birthday -->
        <div class="text-4xl mt-5 ml-2 flex items-center">
          <span class="text-gray-500 mr-3">Birthday:</span>
          <span>{{directorList.birthDate}}</span>
        </div>
        <!-- director award -->
        <div class="text-4xl mt-5 ml-6 flex items-center">
          <span class="text-gray-500 mr-3">Awards:</span>
          <span>{{directorList.awards}}</span>
        </div>
        <!-- director summary -->
        <div class="text-4xl mt-6 flex">
          <span class="text-gray-500 mr-3">Summary:</span>
          <span>{{directorList.summary}}</span>
        </div>
      </div>
    </div>

    <hr class="my-20" />

    <!-- masterpiece start -->
    <div class="movSimilar">
      <h1 class="text-white text-7xl font-semibold mb-12 mt-20">knownFor</h1>
      <el-scrollbar class="my-similarpart">
        <ul class="scrollbar-flex-content">
          <li
            v-for="(knownfor,index) in directorList.knownFor"
            :key="index"
            class="scrollbar-demo-item2 flex-col"
          >
            <img
              :src="knownfor.image"
              class="hover:opacity-75 transition ease-in-out"
              @click="toDetail(knownfor.id)"
              alt
            />
            <div class="my-similar-div mt-5">
              <span class="text-white text-4xl mx-3 float-left my-similar-title">{{knownfor.title}}</span>
            </div>
          </li>
        </ul>
      </el-scrollbar>
    </div>
  </div>
</template>

<script>
import { onMounted, ref } from 'vue'
import { useRouter } from 'vue-router'
import axios from 'axios'

export default {
  name: 'Director',
  components: {},
  setup() {
    const directorList = ref({
      image:
        'https://p9.itc.cn/q_70/images03/20210713/a8b1ad51c472434ea691f6b0cadcd020.jpeg',
      name: '',
      role: '',
      height: '',
      birthDate: '',
      awards: '',
      summary: '',
      knownFor: [],
    })

    const directorId = ref('')
    const router = useRouter()

    function toDetail(movie_id) {
      router.push({
        name: 'movdetail',
        params: { id: movie_id },
      })
    }

    onMounted(() => {
      const $router = useRouter()
      directorId.value = $router.currentRoute.value.params.id
      console.log('$router:', directorId.value)
      axios
        .get('https://imdb-api.com/en/API/Name/k_4zq1ilzi/' + directorId.value)
        .then((result) => {
          console.log('the result of directorList', result)
          directorList.value.image = result.data.image
          directorList.value.name = result.data.name
          directorList.value.role = result.data.role
          directorList.value.height = result.data.height
          directorList.value.birthDate = result.data.birthDate
          directorList.value.awards = result.data.awards
          directorList.value.summary = result.data.summary

          result.data.knownFor.forEach((element) => {
            directorList.value.knownFor.push(element)
          })
        })

    })

    return {
      directorList,
      directorId,
      toDetail,
    }
  },
}
</script>


<style lang="less" scoped>
div {
  color: white;
}
.my-dirParent {
  height: 500px;
  margin: 50px auto;
}
.my-imgheight {
  height: 500px;
  width: 400px;
}

// similar part start
.my-similarpart {
  height: 450px;
}
.scrollbar-flex-content {
  display: flex;
}
.scrollbar-demo-item2 {
  flex-shrink: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  width: 300px;
  height: auto;
  margin-right: 15px;
  border-radius: 4px;
  color: var(--el-color-danger);
}
.movSimilar img {
  width: 300px;
  height: 400px;
}
.my-similar-div {
  height: 30px;
  width: 100%;
}
.my-similar-title {
  width: 70%;
  overflow: hidden;
  display: -webkit-box;
  -webkit-box-orient: vertical;
  -webkit-line-clamp: 2;
}
</style>