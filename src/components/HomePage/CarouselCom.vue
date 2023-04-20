<template>
  <div class="right-container">
    <div class="block text-center relative">
      <el-carousel height="500px">
        <el-carousel-item v-for="(movie, index) in nowPlayingMovies" :key="index">
          <div class="absolute inset-0 flex w-full h-full" @click="toDetail(movie.id)">
            <div class="flex-grow bg-gradient-to-r from-gray-900 to-transparent"></div>
            <div class="flex-grow"></div>
            <div class="flex-grow bg-gradient-to-l from-gray-900 to-transparent"></div>
          </div>
          <img
            class="carousel-img object-cover"
            :src="movie.image"
            alt="movie poster"
          />
          <h3 class="small justify-center carousel-h" text="2xl">{{ movie.title }}</h3>
        </el-carousel-item>
      </el-carousel>
    </div>
  </div>
</template>

<script>
import { reactive, onMounted } from 'vue'
import { useRouter } from 'vue-router';


export default {
  name: 'CarouselCom',
  setup() {
    const state = reactive({
      nowPlayingMovies: [
        // Scream VI
        {
          id: 'tt17663992',
          title: 'Scream VI',
          fullTitle: 'Scream VI (2023)',
          year: '2023',
          releaseState: 'Mar 10, 2023',
          image: 'https://www.filmstories.co.uk/wp-content/uploads/2023/03/Scream-VI-header.jpg',
          runtimeMins: null,
          runtimeStr: null,
          plot: null,
          contentRating: null,
          imDbRating: null,
          imDbRatingCount: null,
          metacriticRating: null,
          genres: 'Horror, Mystery, Thriller',
          genreList: [
            {
              key: 'Horror',
              value: 'Horror',
            },
            {
              key: 'Mystery',
              value: 'Mystery',
            },
            {
              key: 'Thriller',
              value: 'Thriller',
            },
          ],
          directors: null,
          directorList: [],
          stars:
            'Melissa Barrera, Courteney Cox, Jenna Ortega, Jasmin Savoy Brown',
          starList: [
            {
              id: null,
              name: 'Melissa Barrera',
            },
            {
              id: null,
              name: 'Courteney Cox',
            },
            {
              id: null,
              name: 'Jenna Ortega',
            },
            {
              id: null,
              name: 'Jasmin Savoy Brown',
            },
          ],
        },
        // Everything Everywhere All at Once
        {
          id: 'tt6710474',
          title: 'Everything Everywhere All at Once',
          fullTitle: 'Everything Everywhere All at Once (2022)',
          year: '2022',
          releaseState: '08 Apr 2022',
          image:
            'https://blog.frame.io/wp-content/uploads/2022/04/B0443-featured-image-1.jpg',
          runtimeMins: '139',
          runtimeStr: '139 mins',
          plot: 'A middle-aged Chinese immigrant is swept up into an insane adventure in which she alone can save existence by exploring other universes and connecting with the lives she could have led.',
          contentRating: 'R',
          imDbRating: '8',
          imDbRatingCount: '363700',
          metacriticRating: '81',
          genres: 'Action, Adventure, Comedy',
          genreList: [
            {
              key: 'Action',
              value: 'Action',
            },
            {
              key: 'Adventure',
              value: 'Adventure',
            },
            {
              key: 'Comedy',
              value: 'Comedy',
            },
          ],
          directors: 'Daniel Kwan, Daniel Scheinert',
          directorList: [
            {
              id: 'nm3453283',
              name: 'Daniel Kwan',
            },
            {
              id: 'nm3215397',
              name: 'Daniel Scheinert',
            },
          ],
          stars: 'Michelle Yeoh, Stephanie Hsu, Jamie Lee Curtis, Ke Huy Quan',
          starList: [
            {
              id: 'nm0000706',
              name: 'Michelle Yeoh',
            },
            {
              id: 'nm3513533',
              name: 'Stephanie Hsu',
            },
            {
              id: 'nm0000130',
              name: 'Jamie Lee Curtis',
            },
            {
              id: 'nm0702841',
              name: 'Ke Huy Quan',
            },
          ],
        },
        // Avatar: The Way of Water
        {
          id: 'tt1630029',
          title: 'Avatar: The Way of Water',
          fullTitle: 'Avatar: The Way of Water (2022)',
          year: '2022',
          releaseState: '16 Dec 2022',
          image:
            'https://wp-uploads.qualbert.com/2022/12/Avatar_Way_of_Water_Wallpaper.jpg',
          runtimeMins: '192',
          runtimeStr: '192 mins',
          plot: "Jake Sully lives with his newfound family formed on the extrasolar moon Pandora. Once a familiar threat returns to finish what was previously started, Jake must work with Neytiri and the army of the Na'vi race to protect their home.",
          contentRating: 'PG-13',
          imDbRating: '7.8',
          imDbRatingCount: '315805',
          metacriticRating: '67',
          genres: 'Action, Adventure, Fantasy',
          genreList: [
            {
              key: 'Action',
              value: 'Action',
            },
            {
              key: 'Adventure',
              value: 'Adventure',
            },
            {
              key: 'Fantasy',
              value: 'Fantasy',
            },
          ],
          directors: 'James Cameron',
          directorList: [
            {
              id: 'nm0000116',
              name: 'James Cameron',
            },
          ],
          stars: 'Sam Worthington, Zoe Saldana, Sigourney Weaver, Stephen Lang',
          starList: [
            {
              id: 'nm0941777',
              name: 'Sam Worthington',
            },
            {
              id: 'nm0757855',
              name: 'Zoe Saldana',
            },
            {
              id: 'nm0000244',
              name: 'Sigourney Weaver',
            },
            {
              id: 'nm0002332',
              name: 'Stephen Lang',
            },
          ],
        },
      ],
      upcomingMovies: [],
      loadingNowPlaying: true,
      loadingUpcoming: true,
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
      ...state,
      toDetail,
      }
  },
}
</script>

<style lang="less" scoped>
.right-container {
  position: relative;
}

.demonstration {
  color: var(--el-text-color-secondary);
}

.el-carousel__item h3 {
  color: #475669;
  opacity: 0.75;
  line-height: 150px;
  margin: 0;
  text-align: center;
}

.el-carousel__item:nth-child(2n) {
  background-color: #99a9bf;
}

.el-carousel__item:nth-child(2n + 1) {
  background-color: #d3dce6;
}

.carousel-img {
  object-fit: cover;
  object-position: center;
  width: 100%;
  height: auto;
}

.carousel-h {
  position: absolute;
}

/deep/.el-carousel__arrow i {
  font-size: 90px !important;
}
/deep/ .el-carousel__arrow {
  width: 100px !important;
  height: 100px !important;
}
/deep/ .el-carousel__button {
  height: 4px !important;
}
</style>