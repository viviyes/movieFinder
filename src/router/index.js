import { createRouter, createWebHashHistory } from 'vue-router'
// import HomeView from '../views/HomeView.vue'

const routes = [
  {
    path: '/',
    name: 'home',
    // component: HomeView
    component: () => import('../views/HomeView.vue')
  },
  {
    path: '/search',
    name: 'search',
    component: () => import('../views/SearchView.vue')
  },
  {
    path: '/recomend',
    name: 'recomend',
    component: () => import('../views/MoRecView.vue')
  },
  {
    path: '/register',
    name: 'register',
    component: () => import('../views/Register.vue')
  },
  {
    path: '/wishlist',
    name: 'wishlist',
    component: () => import('../views/WishlistView.vue')
  },
  {
    path: '/comment',
    name: 'comment',
    component: () => import('../views/CommentView.vue')
  },
  {
    path: '/banlist',
    name: 'banlist',
    component: () => import('../views/BanlistView.vue')
  },
  {
    path: '/searchDetail',
    name: 'searchDetail',
    component: () => import('../views/SearchDetail.vue')
  },
  {
    path: '/movdetail/:id',
    name: 'movdetail',
    component: () => import('../views/MovdetailView.vue')
  },
  {
    path: '/userinfo',
    name: 'userinfo',
    component: () => import('../views/UserinfoView.vue'),
    redirect: '/currentUserInf',
    children:[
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
