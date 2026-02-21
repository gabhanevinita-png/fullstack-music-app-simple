import { Link } from "react-router-dom";

function Navbar() {
  return (
    <nav className="flex justify-between p-5 bg-gray-900 shadow-lg">
      <h1 className="text-2xl font-bold text-purple-500">SoundWave</h1>
      <div className="space-x-6">
        <Link to="/" className="hover:text-purple-400">Home</Link>
        <Link to="/login" className="hover:text-purple-400">Login</Link>
      </div>
    </nav>
  );
}

export default Navbar;