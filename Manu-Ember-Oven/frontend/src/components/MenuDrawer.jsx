import React from 'react';
import { X, ShoppingBag } from 'lucide-react';

const MenuDrawer = ({ isOpen, onClose, menu }) => {
    if (!menu) return null;

    return (
        <>
            {/* Backdrop */}
            {isOpen && (
                <div
                    className="fixed inset-0 bg-black/20 backdrop-blur-sm z-40 transition-opacity"
                    onClick={onClose}
                />
            )}

            {/* Drawer */}
            <div className={`fixed inset-y-0 right-0 w-80 bg-white shadow-2xl z-50 transform transition-transform duration-300 ease-in-out ${isOpen ? 'translate-x-0' : 'translate-x-full'}`}>
                <div className="h-full flex flex-col">
                    <div className="p-4 border-b border-slate-100 flex justify-between items-center bg-orange-50">
                        <h2 className="text-lg font-bold text-slate-800 flex items-center">
                            <ShoppingBag className="w-5 h-5 mr-2 text-orange-600" />
                            Menu
                        </h2>
                        <button onClick={onClose} className="p-1 hover:bg-slate-100 rounded-full transition-colors">
                            <X size={20} className="text-slate-500" />
                        </button>
                    </div>

                    <div className="flex-1 overflow-y-auto p-4 space-y-6">
                        {menu.categories.map((category) => (
                            <div key={category.name} className="space-y-3">
                                <h3 className="text-sm font-semibold text-orange-600 px-2">{category.name}</h3>
                                <div className="space-y-2">
                                    {category.items.map((item) => (
                                        <div key={item.id} className="p-3 bg-white border border-slate-100 rounded-xl hover:shadow-md transition-shadow group">
                                            <div className="flex justify-between items-start mb-1">
                                                <span className="font-medium text-slate-800 group-hover:text-orange-700 transition-colors">{item.name}</span>
                                                {item.popular && (
                                                    <span className="text-[10px] font-bold px-1.5 py-0.5 bg-orange-100 text-orange-600 rounded-full">POPULAR</span>
                                                )}
                                            </div>
                                            <p className="text-xs text-slate-500 line-clamp-2">{item.desc}</p>
                                            <div className="mt-2 text-sm font-semibold text-slate-700">
                                                {typeof item.price === 'object' ? (
                                                    <div className="flex gap-2 flex-wrap">
                                                        {Object.entries(item.price).map(([size, price]) => (
                                                            <span key={size} className="text-xs bg-slate-50 px-2 py-1 rounded-md text-slate-600">
                                                                {size}: {price}
                                                            </span>
                                                        ))}
                                                    </div>
                                                ) : (
                                                    <span>PKR {item.price}</span>
                                                )}
                                            </div>
                                        </div>
                                    ))}
                                </div>
                            </div>
                        ))}
                    </div>
                </div>
            </div>
        </>
    );
};

export default MenuDrawer;
