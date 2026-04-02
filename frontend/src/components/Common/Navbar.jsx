import { Link } from 'react-router-dom';
export function Navbar(){ return <nav className='flex gap-3 p-3'><Link to='/'>Home</Link><Link to='/gacha'>Gacha</Link><Link to='/battle'>Battle</Link><Link to='/collection'>Collection</Link></nav>; }
