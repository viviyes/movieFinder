<template>
  <div class="my-dirParent w-11/12">
    <!-- Basic info of the director -->
    <div class="flex relative">
      <img :src="actorList.image" alt class="rounded-2xl my-imgheight" />
      <div class="ml-20">
        <!-- director name -->
        <h1 class="text-8xl font-semibold">{{actorList.name}}</h1>
        <!-- director role -->
        <div class="text-4xl mt-20 ml-16 flex items-center">
          <span class="text-gray-500 mr-5">Role:</span>
          <span>{{actorList.role}}</span>
        </div>
        <!-- director height -->
        <div class="text-4xl mt-5 ml-8 flex items-center">
          <span class="text-gray-500 mr-3">Height:</span>
          <span>{{actorList.height}}</span>
        </div>
        <!-- director birthday -->
        <div class="text-4xl mt-5 ml-2 flex items-center">
          <span class="text-gray-500 mr-3">Birthday:</span>
          <span>{{actorList.birthDate}}</span>
        </div>
        <!-- director award -->
        <div class="text-4xl mt-5 ml-6 flex items-center">
          <span class="text-gray-500 mr-3">Awards:</span>
          <span>{{actorList.awards}}</span>
        </div>
        <!-- director summary -->
        <div class="text-4xl mt-6 flex">
          <span class="text-gray-500 mr-3">Summary:</span>
          <span>{{actorList.summary}}</span>
        </div>
      </div>
    </div>

    <hr class="my-20" />

    <!-- Knownfor start -->
    <div class="movSimilar">
      <h1 class="text-white text-7xl font-semibold mb-12 mt-20">Masterpiece</h1>
      <el-scrollbar class="my-similarpart">
        <ul class="scrollbar-flex-content">
          <li
            v-for="(knownfor,index) in actorList.knownFor"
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
  name: 'Actor',
  components: {},
  setup() {
    // const actorList = ref({
    //   id: 'nm0000138',
    //   name: 'Leonardo DiCaprio',
    //   role: 'Producer, Actor, Writer',
    //   image:
    //     'https://m.media-amazon.com/images/M/MV5BMjI0MTg3MzI0M15BMl5BanBnXkFtZTcwMzQyODU2Mw@@._V1_Ratio0.6751_AL_.jpg',
    //   summary:
    //     'Leonardo DiCaprio. Actor: Inception. Few actors in the world have had a career quite as diverse as Leonardo DiCaprio&apos;s. DiCaprio has gone from relatively humble beginnings, as a supporting cast member of the sitcom Growing Pains (1985) and low budget horror movies, such as Critters 3 (1991), to a major teenage heartthrob in the 1990s, as the hunky lead actor in movies such as Romeo + Juliet (1996) and Titanic...',
    //   birthDate: '1974-11-11',
    //   deathDate: null,
    //   awards: 'Won 1 Oscar | 102 wins & 263 nominations total',
    //   height: '6′ (1.83 m)',
    //   knownFor: [
    //     {
    //       id: 'tt1375666',
    //       title: 'Inception',
    //       fullTitle: 'Inception (2010)',
    //       year: '2010',
    //       role: 'Cobb',
    //       image:
    //         'https://m.media-amazon.com/images/M/MV5BMjAxMzY3NjcxNF5BMl5BanBnXkFtZTcwNTI5OTM0Mw@@._V1_Ratio0.6767_AL_.jpg',
    //     },
    //     {
    //       id: 'tt0120338',
    //       title: 'Titanic',
    //       fullTitle: 'Titanic (1997)',
    //       year: '1997',
    //       role: 'Jack Dawson',
    //       image:
    //         'https://m.media-amazon.com/images/M/MV5BMDdmZGU3NDQtY2E5My00ZTliLWIzOTUtMTY4ZGI1YjdiNjk3XkEyXkFqcGdeQXVyNTA4NzY1MzY@._V1_Ratio0.6767_AL_.jpg',
    //     },
    //     {
    //       id: 'tt0407887',
    //       title: 'The Departed',
    //       fullTitle: 'The Departed (2006)',
    //       year: '2006',
    //       role: 'Billy',
    //       image:
    //         'https://m.media-amazon.com/images/M/MV5BMTI1MTY2OTIxNV5BMl5BanBnXkFtZTYwNjQ4NjY3._V1_Ratio0.6767_AL_.jpg',
    //     },
    //     {
    //       id: 'tt0993846',
    //       title: 'The Wolf of Wall Street',
    //       fullTitle: 'The Wolf of Wall Street (2013)',
    //       year: '2013',
    //       role: 'Producer',
    //       image:
    //         'https://m.media-amazon.com/images/M/MV5BMjIxMjgxNTk0MF5BMl5BanBnXkFtZTgwNjIyOTg2MDE@._V1_Ratio0.6767_AL_.jpg',
    //     },
    //   ],
    // })

    const actorList = ref({
      image: '',
      name: '',
      role: '',
      height: '',
      birthDate: '',
      awards: '',
      summary: '',
      knownFor: [],
    })

    const actorId = ref('')
    const router = useRouter()

    function toDetail(movie_id) {
      console.log('loggggg', movie_id)
      router.push({
        name: 'movdetail',
        params: { id: movie_id },
      })
    }

    onMounted(() => {
      const $router = useRouter()
      actorId.value = $router.currentRoute.value.params.id
      console.log('$router:', actorId.value)
      axios
        .get('https://imdb-api.com/en/API/Name/k_4zq1ilzi/' + actorId.value)
        .then((result) => {
          console.log('the result of actorList', result)
          actorList.value.image = result.data.image
          actorList.value.name = result.data.name
          actorList.value.role = result.data.role
          actorList.value.height = result.data.height
          actorList.value.birthDate = result.data.birthDate
          actorList.value.awards = result.data.awards
          actorList.value.summary = result.data.summary

          result.data.knownFor.forEach((element) => {
            actorList.value.knownFor.push(element)
          })
        })

        console.log('this is the director list of local',directorList.value);
    })

    return {
      actorList,
      actorId,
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
  //   background-color: pink;
  margin: 50px auto;
}
.my-imgheight {
  height: 500px;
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
  // text-align: center;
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
  // background-color: pink;
}
.my-similar-title {
  width: 70%;
  overflow: hidden; /* 隐藏容器溢出内容 */
  display: -webkit-box; /* 将容器设置为块级弹性容器 */
  -webkit-box-orient: vertical; /* 设置块级容器的方向为垂直方向 */
  -webkit-line-clamp: 2; /* 显示两行文本 */
}
</style>