import building from '@/assets/icons/building-2.svg'
import chart from '@/assets/icons/chart.svg'
import check from '@/assets/icons/check-check.svg'
import user from '@/assets/icons/circle-user.svg'
import database from '@/assets/icons/database.svg'
import download from '@/assets/icons/download.svg'
import fileUser from '@/assets/icons/file-user.svg'
import graduationCap from '@/assets/icons/graduation-cap.svg'
import layersPlus from '@/assets/icons/layers-plus.svg'
import dashboard from '@/assets/icons/layout-dashboard.svg'
import library from '@/assets/icons/library.svg'
import profile from '@/assets/icons/profile.svg'
import search from '@/assets/icons/search.svg'
import drive from '@/assets/icons/square-arrow-right-enter.svg'
import tv from '@/assets/icons/tv-minimal.svg'
import close from '@/assets/icons/x.svg'

export const icons = {
  dashboard,
  students: graduationCap,
  companies: building,
  drives: drive,
  applications: fileUser,
  profile,
  user,
  search,
  close,
  download,
  plus: layersPlus,
  library,
  chart,
  database,
  check,
  tv,
}

export function iconFor(name) {
  return icons[name] || icons.dashboard
}

export default icons
