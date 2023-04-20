<template>
  <!-- the search part -->
  <div class="my-searchPart text-center">
    <!--  Title information  -->
    <h1 class="search-title">Find Movie In MARSEE</h1>
    <!--  Form  -->
    <form class="my-searchForm">
      <input
        autocomplete="off"
        type="text"
        id="text"
        name="text"
        placeholder="Search the key word"
        v-model="keyword"
        required
      />
      <!-- submit btn -->
      <div class="searchBtn" @click="submitBtn">
        <p>Search</p>
      </div>
    </form>
  </div>
  <!-- the result part -->
  <div class="my-resultPart" v-if="toggleResult">
    <h3
      class="my-keywordCopy text-5xl text-opacity-95 font-bold mt-16 mb-5 ml-2 float-left"
    >Results About {{keywordCopy}}</h3>
    <div class="clear-left"></div>
    <div class="m-auto flex-auto grid grid-cols-1 sm:grid-cols-4 gap-4">
      <!-- The movie item part -->
      <div class="movie-item" v-for="(movie,index) in searchMovieList" :key="index">
        <!-- <router-link to="`/movdetail?id=${movie.id}`" > -->
        <div class="text-white" @click="toDetail(movie.id)">
          <img :src="movie.image" class="hover:opacity-75 transition ease-in-out" alt />
          <span class="text-4xl mx-3 my-2.5 float-left my-movtitle">{{movie.title}}</span>
        </div>
        <!-- </router-link> -->
      </div>
    </div>
  </div>
</template>

<script>
import { ref, reactive, inject } from 'vue'
import axios from 'axios'
import { useRouter } from 'vue-router'
import { showLoading, hideLoading } from '../loading';



export default {
  name: 'SearchView',
  setup() {
    const keyword = ref(null)
    const keywordCopy = ref(null)

    const toggleResult = ref(false)
    const searchMovieList = ref([])
    const searchNameList = ref([])

    function submitBtn() {
      console.log(keyword.value)
      keywordCopy.value = keyword.value
      searchMovieList.value = []
      searchNameList.value = []
      showLoading()
      axios
        .get(
          'https://imdb-api.com/en/API/SearchAll/k_4zq1ilzi/' + keyword.value
        )
        .then((result) => {
          hideLoading()
          toggleResult.value = true;
          console.log('search all result',result);
          let filterMovie = result.data.results.filter((item) => {
            return item.resultType != 'Name'
          })
          console.log('这是过滤的电影类型', filterMovie)
          filterMovie.forEach((element) => {
            searchMovieList.value.push(element)
          })

          let filterName = result.data.results.filter((item) => {
            return item.resultType == 'Name'
          })
          console.log('这是过滤的名字类型', filterName)
          filterName.forEach((element) => {
            searchNameList.value.push(element)
          })

          console.log('这是searchNameList', searchNameList)

          console.log('这是searchNameList[0]', searchNameList.value[0].id)

          axios
            .get(
              'https://imdb-api.com/en/API/Name/k_4zq1ilzi/' +
                searchNameList.value[0].id
            )
            .then((result) => {
              console.log('这是name请求的result', result)
              result.data.knownFor.forEach((element) => {
                searchMovieList.value.push(element)
              })
            })
        })
    }


    const router = useRouter()
    function toDetail(id) {
      console.log('loggggg', id)
      router.push({
        name: 'movdetail',
        params: { id: id },
      })
    }

    return {
      submitBtn,
      keyword,
      keywordCopy,
      toggleResult,
      searchMovieList,
      searchNameList,
      toDetail,
    }
  },
}
</script>

<style lang="less" scoped>
// Import the fonts from Google
@import url('https://fonts.googleapis.com/css2?family=Raleway');
@import url('https://fonts.googleapis.com/css2?family=Orbitron');

* {
  margin: 0;
  font-family: 'Raleway', 'sans-serif';
}

.search-title {
  font-size: 50px;
  font-weight: bold;
  color: #dd5239;
  font-family: 'Orbitron', 'sans-serif';
  margin-top: 6%;
}

.my-searchForm {
  display: flex;
  width: 600px;
  height: 50px;
  margin: 50px auto;
}

input[type='text']::placeholder {
  font-size: 15px;
}

input[type='text'] {
  flex: 4;
  display: block;
  padding: 10px;
  border: 1px solid #f7f3f3;
  border-radius: 3px;
  box-sizing: border-box;
  background-color: #4d4c4c26;
  font-size: 20px !important;
  color: white;
}

input[type='text']:focus::placeholder {
  color: transparent;
}

.searchBtn {
  display: flex;
  align-items: center;
  justify-content: center;
  flex: 1;
  margin-left: 50px;
  padding: 5px 10px;
  border: 2px solid #dd5239;
  border-radius: 10px;
  cursor: pointer;
  p {
    user-select: none; /* 不可选中 */
    font-family: 'Orbitron', 'sans-serif';
    font-weight: 600;
    color: #dd5239;
    font-size: 20px;
  }
}

.searchBtn:hover p {
  transform: scale(1.2); /* 鼠标悬浮时放大1.2倍 */
  transition: transform 0.3s ease-in-out; /* 添加过渡效果 */
}

.searchBtn:active {
  transform: translateY(2px); /* 点击时向下平移1像素 */
}

// result part start
.my-resultPart {
  color: #edaa54;
  width: 1200px;
  margin: auto;
  margin-bottom: 50px;
}
.my-keywordCopy {
  margin-bottom: 30px;
  margin-left: 8px;
  height: 30px;
}
img {
  height: 430px;
  width: 280px;
}
.my-movtitle {
  width: 100%;
  overflow: hidden; /* 隐藏容器溢出内容 */
  display: -webkit-box; /* 将容器设置为块级弹性容器 */
  -webkit-box-orient: vertical; /* 设置块级容器的方向为垂直方向 */
  -webkit-line-clamp: 2; /* 显示两行文本 */
}
</style>