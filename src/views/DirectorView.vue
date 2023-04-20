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
    // const directorList = ref({
    //   id: 'nm0634240',
    //   name: 'Christopher Nolan',
    //   role: 'Producer, Writer, Director',
    //   image:
    //     'https://m.media-amazon.com/images/M/MV5BNjE3NDQyOTYyMV5BMl5BanBnXkFtZTcwODcyODU2Mw@@._V1_Ratio0.6751_AL_.jpg',
    //   summary:
    //     'Christopher Nolan. Producer: Tenet. Best known for his cerebral, often nonlinear, storytelling, acclaimed writer-director Christopher Nolan was born on July 30, 1970, in London, England. Over the course of 15 years of filmmaking, Nolan has gone from low-budget independent films to working on some of the biggest blockbusters ever made.\n\nAt 7 years old, Nolan began making short movies with his father&apos;s Super-8 camera. While studying English Literature at University College...',
    //   birthDate: '1970-07-30',
    //   deathDate: null,
    //   awards: 'Nominated for 5 Oscars | 145 wins & 236 nominations total',
    //   height: '5′ 11¼″ (1.81 m)',
    //   knownFor: [
    //     {
    //       id: 'tt6723592',
    //       title: 'Tenet',
    //       fullTitle: 'Tenet (2020)',
    //       year: '2020',
    //       role: 'Producer(produced by, p.g.a.)',
    //       image:
    //         'https://m.media-amazon.com/images/M/MV5BMzU3YWYwNTQtZTdiMC00NjY5LTlmMTMtZDFlYTEyODBjMTk5XkEyXkFqcGdeQXVyMTkxNjUyNQ@@._V1_Ratio0.6767_AL_.jpg',
    //     },
    //     {
    //       id: 'tt1375666',
    //       title: 'Inception',
    //       fullTitle: 'Inception (2010)',
    //       year: '2010',
    //       role: 'Producer',
    //       image:
    //         'https://m.media-amazon.com/images/M/MV5BMjAxMzY3NjcxNF5BMl5BanBnXkFtZTcwNTI5OTM0Mw@@._V1_Ratio0.6767_AL_.jpg',
    //     },
    //     {
    //       id: 'tt0816692',
    //       title: 'Interstellar',
    //       fullTile: 'Interstellar (2014)',
    //       year: '2014',
    //       role: 'Producer',
    //       image:
    //         'https://m.media-amazon.com/images/M/MV5BZjdkOTU3MDktN2IxOS00OGEyLWFmMjktY2FiMmZkNWIyODZiXkEyXkFqcGdeQXVyMTMxODk2OTU@._V1_Ratio0.6767_AL_.jpg',
    //     },
    //     {
    //       id: 'tt5013056',
    //       title: 'Dunkirk',
    //       fullTile: 'Dunkirk (2017)',
    //       year: '2017',
    //       role: 'Producer(produced by, p.g.a.)',
    //       image:
    //         'https://m.media-amazon.com/images/M/MV5BN2YyZjQ0NTEtNzU5MS00NGZkLTg0MTEtYzJmMWY3MWRhZjM2XkEyXkFqcGdeQXVyMDA4NzMyOA@@._V1_Ratio0.6767_AL_.jpg',
    //     },
    //   ],
    // })

    const directorList = ref({
      // image: 'https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRbpUcRchfk3HcpGUhOkbe5zC6zPVAIGu6_nQ&usqp=CAU',
      image: 'https://p9.itc.cn/q_70/images03/20210713/a8b1ad51c472434ea691f6b0cadcd020.jpeg',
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
      console.log('loggggg', movie_id)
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

        console.log('this is the director list of local',directorList.value);
    })

    return {
      directorList,
      directorId,
      toDetail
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