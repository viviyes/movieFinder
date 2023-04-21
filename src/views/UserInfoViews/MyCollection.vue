<template>
  <div class="PopularmovCom">
    <h1 class="title">Wish List</h1>

    <div class="movSimilar">
      <el-scrollbar class="my-similarpart">
        <ul class="scrollbar-flex-content m-auto flex-auto grid grid-cols-1 sm:grid-cols-3 gap-3">
          <li
            v-for="(collection,index) in Collections"
            :key="index"
            class="my-items scrollbar-demo-item2 flex-col"
          >
            <!-- the div of img and mask -->
            <div class="maskimg">
              <div class="my-mask-father">
                <div class="my-mask">
                  <ul class="remoandSee">
                    <li @click="removeItem(index,collection.id)" class="remove">Remove</li>
                    <li @click="toDetail(collection.id)" class="seeDetail">See Details</li>
                  </ul>
                </div>
              </div>

              <img :src="collection.image" class="my-img" alt />
            </div>

            <!-- the div of movie title -->
            <div class="my-similar-div mt-5">
              <span
                class="text-white text-4xl mx-3 float-left my-similar-title"
              >{{collection.title}}</span>
              <span class="text-3xl mx-3 mr-5 float-right text-yellow-400">{{collection.imDbRating}}</span>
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
  name: 'MyWishList',
  setup() {
    let user = JSON.parse(localStorage.getItem('user'))
    const Collections = ref([])

    //the function of remove movie from wish list
    const removeItem = (index, movie_id) => {
      Collections.value.splice(index, 1)
      try {
        axios
          .get(
            '/moapi/user_edit/delete_liked_list' +
              `?user_id=` +
              user.id +
              `&movie_id=` +
              movie_id
          )
          .then((result) => {
            if (result.data.message == 'success') {
              ElNotification({
                title: 'Remove Success',
                message: 'Remove from wish list success!',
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

    onMounted(() => {
      axios
        .get('/moapi/user_edit/show_liked_list' + `?user_id=` + user.id)
        .then((result) => {
          result.data.movies.forEach((element) => {
            Collections.value.unshift(element)
          })
        })
    })

    return {
      Collections,
      toDetail,
      removeItem,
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

.my-similar-title {
  width: 70%;
  overflow: hidden;
  display: -webkit-box;
  -webkit-box-orient: vertical;
  -webkit-line-clamp: 2;
}

//the scroll bar of small section part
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
}

/deep/ .el-scrollbar__bar {
  width: 13px;
}
/deep/ .el-scrollbar__thumb {
  width: 500px !important;
  background-color: white;
}

.remove:hover {
  color: #d9a24e;
}

.seeDetail:hover {
  color: #d9a24e;
}
</style>