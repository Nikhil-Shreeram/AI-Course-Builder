import React from 'react';
import { GraduationCap } from 'lucide-react';

const Header = () => {
  return (
    <header className="bg-white shadow-sm">
      <div className="container mx-auto px-4 py-4">
        <div className="flex items-center gap-3">
          <GraduationCap className="h-8 w-8 text-brand-primary" />
          <span className="text-2xl font-bold text-brand-dark">
            Learn Anything
          </span>
        </div>
      </div>
    </header>
  );
};

export default Header;
