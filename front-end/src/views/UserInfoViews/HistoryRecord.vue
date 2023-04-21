


<template>
  <div class="PopularmovCom">
    <h1 class="title">History Record</h1>

    <div class="movSimilar">
      <el-scrollbar class="my-similarpart">
        <ul class="scrollbar-flex-content m-auto flex-auto grid grid-cols-1 sm:grid-cols-3 gap-3">
          <li
            v-for="(history,index) in historyList"
            :key="index"
            class="my-items scrollbar-demo-item2 flex-col"
          >
            <!-- the div of img and mask -->
            <div class="maskimg">
              <div class="my-mask-father">
                <div class="my-mask">
                  <ul class="remoandSee">
                    <li @click="removeItem(index, history.movie.id)" class="remove">Remove</li>
                    <li>{{history.watch_time}}</li>
                    <li @click="toDetail(history.movie.id)" class="seeDetail">See Details</li>
                  </ul>
                </div>
              </div>

              <img :src="history.movie.image" class="my-img" alt />
            </div>

            <!-- the div of movie title -->
            <div class="my-similar-div mt-5">
              <span
                class="text-white text-4xl mx-3 float-left my-similar-title"
              >{{history.movie.title}}</span>
              <span
                class="text-3xl mx-3 mr-5 float-right text-yellow-400"
              >{{history.movie.imDbRating}}</span>
            </div>
          </li>
        </ul>
      </el-scrollbar>
    </div>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import axios from 'axios'
import { useRouter } from 'vue-router'
import { ElNotification } from 'element-plus'

export default {
  name: 'PopularmovCom',
  setup() {
    let user = JSON.parse(localStorage.getItem('user'))
    const movieId = ref('')

    const historyList = ref([])

    onMounted(() => {
      axios
        .get('/moapi/user_edit/show_history' + `?user_id=` + user.id)
        .then((result) => {
          result.data.movies.forEach((element) => {
            historyList.value.push(element)
          })
        })
    })

    // the function of remove movie from history
    const removeItem = (index, movie_id) => {
      historyList.value.splice(index, 1)
      try {
        axios
          .get(
            '/moapi/user_edit/delete_history' +
              `?user_id=` +
              user.id +
              `&movie_id=` +
              movie_id
          )
          .then((result) => {
            console.log(result.data.message)
            if (result.data.message == 'success') {
              ElNotification({
                title: ' Remove Success',
                message: 'Remove from history success!',
                type: 'success',
              })
            }
          })
      } catch (error) {
        console.error(error)
      }
    }

    const router = useRouter()
    function toDetail(id) {
      router.push({
        name: 'movdetail',
        params: { id: id },
      })
    }
    return {
      toDetail,
      removeItem,
      historyList,
    }
  },
}
</script>

<style lang="less" scoped>
.PopularmovCom {
  width: 95%;
  height: 95%;
  margin: auto;
  padding-top: 15px;
}
.title {
  margin-bottom: 20px;
  font-size: 30px;
  font-weight: 600;
  font-family: 'Raleway', 'sans-serif';
  color: #c6c6cd;
}
img {
  height: 430px;
  width: 280px;
}
.my-similar-title {
  width: 70%;
  overflow: hidden;
  display: -webkit-box;
  -webkit-box-orient: vertical;
  -webkit-line-clamp: 2;
}

// small part scroll bar part
.my-similarpart {
  height: 500px;
}
.maskimg {
  position: relative;
  width: 100%;
  height: auto;
}
.my-mask-father {
  display: none;
}
.maskimg:hover .my-mask-father {
  display: block !important;
  z-index: 999;
}
.my-mask {
  position: absolute;
  display: none;
  display: flex;
  flex-direction: column;
  justify-content: center;
  left: 0;
  top: 0;
  width: 100%;
  height: 100%;
  background-color: rgba(0, 0, 0, 0.8);
}
.remoandSee {
  color: white;
  font-size: 28px;
  font-weight: 600;
  text-align: center;
  li {
    margin-top: 30px;
    cursor: pointer;
  }
}
.my-img {
  width: 100%;
  height: auto;
  max-height: 500px;
}

.remove:hover {
  color: #d9a24e;
}

.seeDetail:hover {
  color: #d9a24e;
}

/deep/ .el-scrollbar__bar {
  width: 13px;
}
/deep/ .el-scrollbar__thumb {
  width: 500px !important;
  background-color: white;
}
</style>