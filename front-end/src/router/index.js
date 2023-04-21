import { createRouter, createWebHashHistory } from 'vue-router'

const routes = [
  //go to home page
  {
    path: '/',
    name: 'home',
    component: () => import('../views/HomeView.vue')
  },
  //go to search page
  {
    path: '/search',
    name: 'search',
    component: () => import('../views/SearchView.vue')
  },
  //go to recomend page
  {
    path: '/recomend',
    name: 'recomend',
    component: () => import('../views/MoRecView.vue'),
    children: [
      {
        // child router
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
        path: '/comingSoon',
        name: 'comingSoon',
        component: () => import('../components/MovRecom/ComingSoon.vue')
      },
      {
        path: '/moreChoice',
        name: 'moreChoice',
        component: () => import('../components/MovRecom/MoreChoice.vue')
      },
    ]
  },
  // go to register page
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
  // go to movieDetail page
  {
    path: '/movdetail/:id',
    name: 'movdetail',
    component: () => import('../views/MovdetailView.vue')
  },
  // go to TVDetail page
  {
    path: '/TVdetail/:id',
    name: 'tvdetail',
    component: () => import('../views/TVDetailView.vue')
  },
  {
    // go to director page
    path: '/director/:id',
    name: 'director',
    component: () => import('../views/DirectorView.vue')
  },
  {
    // go to others wishlist page
    path: '/otherWishList/:id',
    name: 'otherWishList',
    component: () => import('../views/OtherWIshList.vue')
  },
  // go to userinfo page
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
  scrollBehavior(savedPosition) {
    if (savedPosition) {
      return savedPosition;
    } else {
      return { top: 0 };
    }
  }
})

export default router
