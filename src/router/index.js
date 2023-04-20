import { createRouter, createWebHashHistory } from 'vue-router'
// import HomeView from '../views/HomeView.vue'

const routes = [
  // 跳转到home首页
  {
    path: '/',
    name: 'home',
    // component: HomeView
    component: () => import('../views/HomeView.vue')
  },
  // 跳转到搜索页
  {
    path: '/search',
    name: 'search',
    component: () => import('../views/SearchView.vue')
  },
  // 跳转到推荐页
  {
    path: '/recomend',
    name: 'recomend',
    component: () => import('../views/MoRecView.vue'),
    children: [
      {
        // 子路由
        path: '/top250movies',
        name: 'top250movies',
        component: () => import('../components/MovRecom/Top250Movies.vue')
      },
      {
        path: '/top250TVs',
        name: 'Top250TVs',
        component: () => import('../components/MovRecom/Top250TVs.vue')
      },
      {
        path: '/inTheater',
        name: 'inTheater',
        component: () => import('../components/MovRecom/InTheater.vue')
      },
      {
        path: '/moreChoice',
        name: 'moreChoice',
        component: () => import('../components/MovRecom/MoreChoice.vue')
      },
    ]
  },
  // 跳转到注册页
  {
    path: '/logindefault',
    name: 'logindefault',
    redirect: '/logindefault/login',

    component: () => import('../views/LoginDefault.vue'),
    children: [
      {
        path: 'login',
        name: 'login',
        component: () => import('../components/LoginRegister/Login.vue')
      },
      {
        path: 'register',
        name: 'register',
        component: () => import('../components/LoginRegister/Register.vue')
      },
      {
        path: 'checkemail',
        name: 'checkemail',
        component: () => import('../components/LoginRegister/CheckEmail.vue')
      },
    ]
  },
  // 跳转到movieDetail页 电影详情
  {
    path: '/movdetail/:id',
    name: 'movdetail',
    component: () => import('../views/MovdetailView.vue')
  },
  // 跳转到TVDetail页电视剧详情
  {
    path: '/TVdetail/:id',
    name: 'tvdetail',
    component: () => import('../views/TVDetailView.vue')
  },
  {
    // 跳转到导演页面
    path: '/director/:id',
    name: 'director',
    component: () => import('../views/DirectorView.vue')
  },
  {
    // 跳转到其他人的wishlist页面
    path: '/otherWishList/:id',
    name: 'otherWishList',
    component: () => import('../views/OtherWIshList.vue')
  },
  // 跳转到userinfo页
  {
    path: '/userinfo',
    name: 'userinfo',
    component: () => import('../views/UserinfoView.vue'),
    redirect: '/currentUserInf',
    children: [
      {
        path: '/currentUserInf',
        name: 'currentUserInf',
        component: () => import('../views/UserInfoViews/CurrentUserInf')
      },
      {
        path: '/historyRecord',
        name: 'historyRecord',
        component: () => import('../views/UserInfoViews/HistoryRecord')
      },
      {
        path: '/modifyInfo',
        name: 'modifyInfo',
        component: () => import('../views/UserInfoViews/ModifyInfo')
      },
      {
        path: '/myCollection',
        name: 'myCollection',
        component: () => import('../views/UserInfoViews/MyCollection')
      },
      {
        path: '/bannedList',
        name: 'bannedList',
        component: () => import('../views/UserInfoViews/BannedList')
      },
    ]
  },
]

const router = createRouter({
  history: createWebHashHistory(),
  routes,
  scrollBehavior(to, from, savedPosition) {
    if (savedPosition) {
      return savedPosition;
    } else {
      return { top: 0 };
    }
  }
})

export default router
