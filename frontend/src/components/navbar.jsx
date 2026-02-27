
import React, { useState } from 'react';
import '../css/navbar.css'; 
import { Link, useNavigate } from 'react-router-dom';

const NavBar = () => {
  const navigate = useNavigate();
  return (
    <nav className="navbar">
      <div className="container">
        <Link to="/" className="logo">
          <span className="logo-text">Url Shortener</span>
        </Link>
        <div className="navbar-links">
              <Link to="/" className="nav-link">Create short url</Link>
              <Link to="/dashboard" className="nav-link">Analytics Dashboard</Link>
        </div>
      </div>
    </nav>
  );
};

export default NavBar;