import { Routes, Route } from 'react-router-dom';
import { Navbar } from '../components/Common/Navbar';
import { GachaPage } from './GachaPage';
import { BattlePage } from './BattlePage';
import { CollectionPage } from './CollectionPage';
import { ProfilePage } from './ProfilePage';
import { Leaderboard } from './Leaderboard';
import { BannerAd } from '../components/Ads/BannerAd';

export function App() {
  return (
    <div className='min-h-screen pb-14'>
      <Navbar />
      <Routes>
        <Route path='/' element={<div className='p-4'>WikiGacha Viral Edition</div>} />
        <Route path='/gacha' element={<GachaPage />} />
        <Route path='/battle' element={<BattlePage />} />
        <Route path='/collection' element={<CollectionPage />} />
        <Route path='/profile' element={<ProfilePage />} />
        <Route path='/leaderboard' element={<Leaderboard />} />
      </Routes>
      <BannerAd />
    </div>
  );
}
