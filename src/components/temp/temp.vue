// <template>
//   <div class="home">
//     <div class="right-container">
//       <div class="block text-center">
//         <!-- <span class="demonstration">Switch when indicator is hovered (default)</span> -->
//         <el-carousel height="500px">
//           <!-- <div class="casousel-mask"></div> -->
//           <el-carousel-item v-for="(movie, index) in nowPlayingMovies" :key="index">
//             <!-- <h3 class="small justify-center" text="2xl">{{ movie.title }}</h3> -->
//             <img class="carousel-img" :src="movie.image" alt="movie poster" />
//             <h3 class="small justify-center carousel-h" text="2xl">{{ movie.title }}</h3>
//           </el-carousel-item>
//         </el-carousel>
//       </div>
//     </div>
//   </div>
// </template>

// <script>
// // @ is an alias to /src
// import { reactive, onMounted } from 'vue'
// import HotMovCom from '../components/HotMovies/HotmovCom.vue'
// export default {
//   name: 'Home',
//   components: {
//     HotMovCom
//   },
//   setup() {
//     const state = reactive({
//       nowPlayingMovies: [
//         {
//           id: 'tt17663992',
//           title: 'Scream VI',
//           fullTitle: 'Scream VI (2023)',
//           year: '2023',
//           releaseState: 'Mar 10, 2023',
//           image:
//             'https://i.ytimg.com/vi/c1nYF21FGS4/maxresdefault.jpg',
//           runtimeMins: null,
//           runtimeStr: null,
//           plot: null,
//           contentRating: null,
//           imDbRating: null,
//           imDbRatingCount: null,
//           metacriticRating: null,
//           genres: 'Horror, Mystery, Thriller',
//           genreList: [
//             {
//               key: 'Horror',
//               value: 'Horror',
//             },
//             {
//               key: 'Mystery',
//               value: 'Mystery',
//             },
//             {
//               key: 'Thriller',
//               value: 'Thriller',
//             },
//           ],
//           directors: null,
//           directorList: [],
//           stars:
//             'Melissa Barrera, Courteney Cox, Jenna Ortega, Jasmin Savoy Brown',
//           starList: [
//             {
//               id: null,
//               name: 'Melissa Barrera',
//             },
//             {
//               id: null,
//               name: 'Courteney Cox',
//             },
//             {
//               id: null,
//               name: 'Jenna Ortega',
//             },
//             {
//               id: null,
//               name: 'Jasmin Savoy Brown',
//             },
//           ],
//         },
//         {
//           id: 'tt12261776',
//           title: '65',
//           fullTitle: '65 (2023)',
//           year: '2023',
//           releaseState: 'Mar 10, 2023',
//           image: 'https://www.creedmovie.net/images/share.jpg',
//           runtimeMins: null,
//           runtimeStr: null,
//           plot: null,
//           contentRating: null,
//           imDbRating: null,
//           imDbRatingCount: null,
//           metacriticRating: null,
//           genres: 'Action, Adventure, Drama',
//           genreList: [
//             {
//               key: 'Action',
//               value: 'Action',
//             },
//             {
//               key: 'Adventure',
//               value: 'Adventure',
//             },
//             {
//               key: 'Drama',
//               value: 'Drama',
//             },
//           ],
//           directors: null,
//           directorList: [],
//           stars: 'Adam Driver, Ariana Greenblatt, Chloe Coleman, Nika King',
//           starList: [
//             {
//               id: null,
//               name: 'Adam Driver',
//             },
//             {
//               id: null,
//               name: 'Ariana Greenblatt',
//             },
//             {
//               id: null,
//               name: 'Chloe Coleman',
//             },
//             {
//               id: null,
//               name: 'Nika King',
//             },
//           ],
//         },
//         {
//           id: 'tt15339570',
//           title: 'Champions',
//           fullTitle: 'Champions (2023)',
//           year: '2023',
//           releaseState: 'Mar 10, 2023',
//           image:
//             'https://stevivor.com/wp-content/uploads/2023/01/scream-6-990x556.jpg',
//           runtimeMins: null,
//           runtimeStr: null,
//           plot: null,
//           contentRating: null,
//           imDbRating: null,
//           imDbRatingCount: null,
//           metacriticRating: null,
//           genres: 'Comedy, Drama, Sport',
//           genreList: [
//             {
//               key: 'Comedy',
//               value: 'Comedy',
//             },
//             {
//               key: 'Drama',
//               value: 'Drama',
//             },
//             {
//               key: 'Sport',
//               value: 'Sport',
//             },
//           ],
//           directors: null,
//           directorList: [],
//           stars: 'Woody Harrelson, Kaitlin Olson, Matt Cook, Ernie Hudson',
//           starList: [
//             {
//               id: null,
//               name: 'Woody Harrelson',
//             },
//             {
//               id: null,
//               name: 'Kaitlin Olson',
//             },
//             {
//               id: null,
//               name: 'Matt Cook',
//             },
//             {
//               id: null,
//               name: 'Ernie Hudson',
//             },
//           ],
//         },
//       ],
//       upcomingMovies: [],
//       loadingNowPlaying: true,
//       loadingUpcoming: true,
//     })
//     const fetchNowPlayingMovies = async () => {
//       try {
//         // const response = await fetch('https://imdb-api.com/en/API/ComingSoon/k_85s70zat');
//         // const data = await response.json();
//         // console.log(data);
//         // state.nowPlayingMovies = data.Search.map((movie) => ({
//         //   title: movie.Title,
//         //   poster: movie.Poster,
//         //   releaseDate: movie.Released,
//         //   overview: movie.Plot,
//         // }));
//         // state.loadingNowPlaying = false;
//       } catch (error) {
//         console.error(error)
//       }
//     }
//     onMounted(() => {
//       fetchNowPlayingMovies()
//       // fetchUpcomingMovies();
//     })

//     return { ...state }
//   },
// }
// </script>


// <style lang="less" scoped>
// .right-container {
//   position: relative;
// }
// .casousel-mask {
//   position: absolute;
//   top: 0;
//   right: 0;
//   width: 100%;
//   height: 500px;
//   // background-color: pink;
//   z-index: 999;
//   background: linear-gradient(
//     to right,
//     rgb(0, 0, 0, 1),
//     rgba(255, 253, 253, 0),
//     // rgba(0, 0, 0, 1)
//   );
// }
// .demonstration {
//   color: var(--el-text-color-secondary);
// }

// .el-carousel__item h3 {
//   color: #475669;
//   opacity: 0.75;
//   line-height: 150px;
//   margin: 0;
//   text-align: center;
// }

// .el-carousel__item:nth-child(2n) {
//   background-color: #99a9bf;
// }

// .el-carousel__item:nth-child(2n + 1) {
//   background-color: #d3dce6;
// }

// .carousel-img {
//   object-fit: cover;
//   object-position: center;
//   width: 100%;
//   height: auto;
// }

// .carousel-h {
//   position: absolute;
// }

// // .el-carousel__arrow svg {
// // width: 40px;
// // height: 40px;
// // }

// /deep/.el-carousel__arrow i {
//   font-size: 90px !important;
// }
// /deep/ .el-carousel__arrow {
//   width: 100px !important;
//   height: 100px !important;
// }



// </style>










// <template>
//   <div>
//     <div class="w">
//       <h1 class="search-title">Register In MARSEE</h1>
//       <div class="reg_form">
//         <form action>
//           <ul>
//             <li>
//               <label for>Email:</label>
//               <input type="text" class="inp" />
//               <span class="error">
//                 <i class="error_icon"></i> 手机号格式不正确，请重新输入
//               </span>
//             </li>
//             <li>
//               <label for>短信验证码:</label>
//               <input type="text" class="inp" />
//             </li>
//             <li>
//               <label for>登陆密码:</label>
//               <input type="password" class="inp" />
//             </li>
//             <li class="safe">
//               安全程度
//               <em class="ruo">弱</em>
//               <em class="zhong">中</em>
//               <em class="qiang">强</em>
//             </li>
//             <li>
//               <label for>确认密码:</label>
//               <input type="password" class="inp" />
//             </li>
//             <li class="agree">
//               <input type="checkbox" name id />
//               同意协议并注册
//               <a href="#">《知晓用户协议》</a>
//             </li>
//             <li>
//               <input type="submit" value="完成注册" class="btn" />
//             </li>
//           </ul>
//         </form>
//       </div>
//     </div>
//   </div>
// </template>

// <script>
// export default {}
// </script>

// <style lang="less" scoped>
// // Import the fonts from Google
// @import url('https://fonts.googleapis.com/css2?family=Raleway');
// @import url('https://fonts.googleapis.com/css2?family=Orbitron');
// .w {
//   width: 600px;
//   height: 600px;
//   margin: auto;
//   background-color: pink;
//   margin-top: 80px;
// }
// .search-title {
//   font-size: 50px;
//   font-weight: bold;
//   color: #dd5239;
//   font-family: 'Orbitron', 'sans-serif';
//   margin-top: 6%;
// }

// </style>