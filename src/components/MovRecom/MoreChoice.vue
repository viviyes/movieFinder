<template>
  <div class="moreChoice">
    <div class="choicePart">
      <!-- gener part start -->
      <div class="my-geners flex mt-8">
        <h1 class="text-4xl mr-5" @click="generReset">Genres</h1>
        <ul>
          <li
            v-for="(item, index) in generList"
            :key="index"
            :class="{ actived1: index == isactive1 }"
            @click="generSelect(item.name, index)"
          >{{ item.name }}</li>
        </ul>
      </div>
      <!-- gener part end -->

      <div class="separator"></div>

      <!-- region part start -->
      <div class="my-geners flex">
        <h1 class="text-4xl mr-5" @click="regionReset">Region</h1>
        <ul>
          <li
            v-for="(region, index) in regionList"
            :key="index"
            :class="{ actived2: index == isactive2 }"
            @click="regionSelect(region.name, index)"
          >{{ region.name }}</li>
        </ul>
      </div>
      <!-- region part end -->

      <div class="separator"></div>

      <!-- year part start -->
      <div class="my-geners flex mb-8">
        <h1 class="text-4xl mr-5 my-year" @click="yearReset">Year</h1>
        <ul class="my-yearli">
          <li
            v-for="(year, index) in yearList"
            :key="index"
            :class="{ actived3: index == isactive3 }"
            @click="yearSelect(year.name, index)"
          >{{ year.name }}</li>
        </ul>
      </div>
      <!-- year part end -->
    </div>
    <!-- order btn part -->
    <div class="my-order">
      <div class="po-asce" @click="po_asce">
        <div class="po-asce-svg">
          <svg
            t="1681827656521"
            class="icon"
            viewBox="0 0 1024 1024"
            version="1.1"
            xmlns="http://www.w3.org/2000/svg"
            p-id="2395"
            width="32"
            height="32"
          >
            <path
              d="M613.6 251.5H147.1c-17.9 0-32.4-14.5-32.4-32.4s14.5-32.4 32.4-32.4h466.5c17.9 0 32.4 14.5 32.4 32.4s-14.5 32.4-32.4 32.4zM613.6 437.1H147.1c-17.9 0-32.4-14.5-32.4-32.4s14.5-32.4 32.4-32.4h466.5c17.9 0 32.4 14.5 32.4 32.4 0 17.8-14.5 32.4-32.4 32.4zM613.6 622.6H147.1c-17.9 0-32.4-14.5-32.4-32.4s14.5-32.4 32.4-32.4h466.5c17.9 0 32.4 14.5 32.4 32.4s-14.5 32.4-32.4 32.4zM613.6 808.2H147.1c-17.9 0-32.4-14.5-32.4-32.4s14.5-32.4 32.4-32.4h466.5c17.9 0 32.4 14.5 32.4 32.4s-14.5 32.4-32.4 32.4zM776.8 831.9c-17.9 0-32.4-14.5-32.4-32.4V200.4c0-12.3 6.9-23.5 17.9-29 11-5.5 24.1-4.3 33.9 3.1l137.6 103.2c14.3 10.7 17.2 31 6.5 45.4-10.8 14.3-31.1 17.2-45.4 6.5l-85.7-64.3v534.3c0 17.8-14.5 32.3-32.4 32.3z"
              fill="#adadb1"
              p-id="2396"
            />
          </svg>
        </div>
        <span
          :class="{ activebtn: activebtn1}"
          @click="activebtn1 = !activebtn1"
        >Popularity Ascending(Default)</span>
      </div>
      <div class="rating-desc" @click="rating_asce">
        <div class="rating-desc-svg">
          <svg
            t="1681827656521"
            class="icon"
            viewBox="0 0 1024 1024"
            version="1.1"
            xmlns="http://www.w3.org/2000/svg"
            p-id="2395"
            width="32"
            height="32"
          >
            <path
              d="M613.6 251.5H147.1c-17.9 0-32.4-14.5-32.4-32.4s14.5-32.4 32.4-32.4h466.5c17.9 0 32.4 14.5 32.4 32.4s-14.5 32.4-32.4 32.4zM613.6 437.1H147.1c-17.9 0-32.4-14.5-32.4-32.4s14.5-32.4 32.4-32.4h466.5c17.9 0 32.4 14.5 32.4 32.4 0 17.8-14.5 32.4-32.4 32.4zM613.6 622.6H147.1c-17.9 0-32.4-14.5-32.4-32.4s14.5-32.4 32.4-32.4h466.5c17.9 0 32.4 14.5 32.4 32.4s-14.5 32.4-32.4 32.4zM613.6 808.2H147.1c-17.9 0-32.4-14.5-32.4-32.4s14.5-32.4 32.4-32.4h466.5c17.9 0 32.4 14.5 32.4 32.4s-14.5 32.4-32.4 32.4zM776.8 831.9c-17.9 0-32.4-14.5-32.4-32.4V200.4c0-12.3 6.9-23.5 17.9-29 11-5.5 24.1-4.3 33.9 3.1l137.6 103.2c14.3 10.7 17.2 31 6.5 45.4-10.8 14.3-31.1 17.2-45.4 6.5l-85.7-64.3v534.3c0 17.8-14.5 32.3-32.4 32.3z"
              fill="#adadb1"
              p-id="2396"
            />
          </svg>
        </div>
        <span :class="{ activebtn: !activebtn1}" @click="activebtn1 = !activebtn1">Rating Descending</span>
      </div>
      <div style="clear: both;"></div>
    </div>
    <!-- The results part -->
    <div class="resultPart">
      <div class="m-auto flex-auto grid grid-cols-1 sm:grid-cols-4 gap-4">
        <div class="movie-item" v-for="movie in movieInfo.movieList" :key="movie.id">
          <div class="text-white" @click="toDetail(movie.id)">
            <img :src="movie.image" class="hover:opacity-75 transition ease-in-out" alt />
            <span class="text-4xl mx-3 my-2.5 float-left my-movtitle">{{movie.title}}</span>
            <span
              class="text-3xl mx-3 my-2.5 mr-10 float-right text-yellow-400"
            >{{movie.imDbRating}}</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { onMounted, reactive, ref } from 'vue'
import axios from 'axios'
import { useRouter } from 'vue-router'
import { showLoading, hideLoading } from '../../loading';


export default {
  name: 'MoreChoice',
  components: {},

  setup() {
    function generReset() {
      isactive1.value = -1
      apiParam[0] = ''
      axiosGet()
    }
    function regionReset() {
      isactive2.value = -1
      apiParam[1] = ''
      axiosGet()
    }
    function yearReset() {
      isactive3.value = -1
      apiParam[2] = ''
      axiosGet()
    }

    const activebtn1 = ref(true)


    const generList = [
      { name: 'Adventure' },
      { name: 'Animation' },
      { name: 'Comedy' },
      { name: 'Crime' },
      { name: 'Documentary' },
      { name: 'Drama' },
      { name: 'Family' },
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
      { name: 'Canada' },
      { name: 'China' },
      { name: 'France' },
      { name: 'Germany' },
      { name: 'India' },
      { name: 'Ireland' },
      { name: 'Italy' },
      { name: 'Japan' },
      { name: 'Korea' },
      { name: 'Mexico' },
      { name: 'Spain' },
      { name: 'Thailand' },
      { name: 'US' },
      { name: 'UK' },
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

    const apiString = {
      generArry: [
        'Adventure',
        'Animation',
        'Comedy',
        'Crime',
        'Documentary',
        'Drama',
        'Family',
        'History',
        'Horror',
        'Mystery',
        'Romance',
        'Sport',
        'Thriller',
        'War',
      ],
      regionShort: [
        'au',
        'ca',
        'cn',
        'fr',
        'de',
        'in',
        'ie',
        'it',
        'jp',
        'xko',
        'mx',
        'es',
        'th',
        'us',
        'uk',
      ],
      yearDate: [
        '2023-01-01,2024-01-01',
        '2022-01-01,2023-01-01',
        '2021-01-01,2022-01-01',
        '2020-01-01,2021-01-01',
        '2019-01-01,2020-01-01',
        '2018-01-01,2019-01-01',
        '2017-01-01,2018-01-01',
        '2016-01-01,2017-01-01',
        '2015-01-01,2016-01-01',
        '2014-01-01,2015-01-01',
        '2013-01-01,2014-01-01',
        '2012-01-01,2013-01-01',
        '2011-01-01,2012-01-01',
        '2010-01-01,2011-01-01',
      ],
    }

    const isactive1 = ref(-1)
    const isactive2 = ref(-1)
    const isactive3 = ref(-1)

    const movieInfo = reactive({
      movieList: [],
    })
    const apiParam = reactive(['', '', '', '', ''])

    function axiosGet() {
showLoading();
      axios
        .get(
          'https://imdb-api.com/API/AdvancedSearch/k_4zq1ilzi?' +
            //gener
            apiParam[0] +
            // region
            apiParam[1] +
            //year
            apiParam[2] +
            //oscar
            apiParam[3] +
            //rating
            apiParam[4]
        )
        .then((result) => {
          hideLoading();
          console.log('axiosGet function', result)
          movieInfo.movieList = result.data.results
        })
    }

    // the function of selec gener
    const generSelect = (gener, index) => {
      console.log('generSelect', gener)
      isactive1.value = index
      apiParam[0] = 'genres=' + apiString.generArry[index] + '&'
      apiParam[1] = apiParam[1] ? apiParam[1] : ''
      apiParam[2] = apiParam[2] ? apiParam[2] : ''
      apiParam[3] = ''
      apiParam[4] = ''
      axiosGet()
    }

    // the function of selec region
    const regionSelect = (region, index) => {
      console.log('regionSelect', region)
      isactive2.value = index
      apiParam[1] = 'countries=' + apiString.regionShort[index] + '&'
      apiParam[0] = apiParam[0] ? apiParam[0] : ''
      apiParam[2] = apiParam[2] ? apiParam[2] : ''
      apiParam[3] = ''
      apiParam[4] = ''
      axiosGet()
    }

    // the function of selec year
    const yearSelect = (year, index) => {
      console.log('yearSelect', year)
      isactive3.value = index
      apiParam[2] = 'release_date=' + apiString.yearDate[index] + '&'
      apiParam[0] = apiParam[0] ? apiParam[0] : ''
      apiParam[1] = apiParam[1] ? apiParam[1] : ''
      apiParam[3] = ''
      apiParam[4] = ''
      axiosGet()
    }

    onMounted(() => {
      apiParam[3] = 'groups=oscar_winners&'
      axiosGet()
    })

    const router = useRouter()
    function toDetail(id) {
      console.log('loggggg', id)
      router.push({
        name: 'movdetail',
        params: { id: id },
      })
    }

    function rating_asce() {
      apiParam[4] = 'sort=user_rating,desc'
      axiosGet()
    }

    function po_asce() {
      apiParam[4] = ''
      axiosGet()
    }

    return {
      generList,
      regionList,
      yearList,
      movieInfo,
      generSelect,
      regionSelect,
      yearSelect,
      isactive1,
      isactive2,
      isactive3,
      generReset,
      regionReset,
      yearReset,
      toDetail,
      axiosGet,
      rating_asce,
      po_asce,
      activebtn1
    }
  },
}
</script>

<style lang="less" scoped>
li {
  display: inline-block;
}
.moreChoice {
  width: 1200px;
  margin: auto;
  margin-top: 30px;
}
.choicePart {
  padding: 30px;
  background-color: #25252a;
}

.my-nav-ul li {
  margin: 20px;
}
.my-nav-ul li:hover {
  color: #f53812;
}
.active-link {
  color: #f53812;
}

.my-geners {
  color: #adadb1;
}
.my-geners h1 {
  background-color: #32323b;
  width: 135px;
  height: 38px;
  line-height: 38px;
  text-align: center;
  border-radius: 6px;
  font-weight: 600;
}
.my-geners h1:hover {
  cursor: pointer;
  background-color: #4c4c58;
}
.my-geners ul li {
  font-size: 23px;
  margin-right: 20px;
}
.my-geners ul li:hover {
  color: #f53812;
  cursor: pointer;
}
.actived1,
.actived2,
.actived3 {
  color: #f53812;
}

.my-geners .my-year {
  width: 120px;
}
.my-geners .my-yearli li {
  font-size: 20px;
  height: 38px;
  line-height: 38px;
}
.separator {
  height: 2px;
  width: auto;
  background-color: #32323a;
  margin: 15px 0;
}
//order btn start
.my-order {
  margin: 15px 0 10px 5px;
  color: #dadadd;
  font-size: 20px;
}
.po-asce {
  display: flex;
  margin-left: 25px;
  float: left;
}
.rating-desc {
  display: flex;
  float: right;
  margin-right: 25px;
}

.rating-desc:hover {
  color: #f53812;
  cursor: pointer;
}

.po-asce:hover {
  color: #f53812;
  cursor: pointer;
}
.order_actived1 {
  color: red;
}
.activebtn {
  color: red;
}
//order btn end

//result part start
.resultPart {
  color: #edaa54;
  //   background-color: pink;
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