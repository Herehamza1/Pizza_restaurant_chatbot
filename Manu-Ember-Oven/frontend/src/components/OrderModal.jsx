import React, { useState } from 'react';
import { ShoppingCart } from 'lucide-react';
import axios from 'axios';

const OrderModal = ({ isOpen, onClose, items, total, customerName, onConfirm }) => {
    if (!isOpen) return null;
    const [isSubmitting, setIsSubmitting] = useState(false);

    const handleConfirm = async () => {
        setIsSubmitting(true);
        await onConfirm();
        setIsSubmitting(false);
    };

    return (
        <div className="fixed inset-0 bg-black/40 backdrop-blur-sm z-50 flex items-center justify-center p-4">
            <div className="bg-white rounded-2xl shadow-xl w-full max-w-md overflow-hidden animate-in fade-in zoom-in duration-200">
                <div className="p-6 border-b border-slate-100 bg-orange-50">
                    <div className="flex justify-between items-center">
                        <h3 className="text-xl font-bold text-slate-800 flex items-center">
                            <ShoppingCart className="w-6 h-6 mr-2 text-orange-600" />
                            Confirm Order
                        </h3>
                        <span className="text-sm text-slate-500">{customerName}</span>
                    </div>
                </div>

                <div className="p-6 space-y-4">
                    <div className="space-y-2">
                        {items.map((item, idx) => (
                            <div key={idx} className="flex justify-between items-center py-2 border-b border-slate-50 last:border-0">
                                <div>
                                    <p className="font-medium text-slate-800">{item.id} <span className="text-xs text-slate-400 font-normal">({item.size || 'std'})</span></p>
                                </div>
                                <div className="text-right">
                                    <p className="text-sm font-semibold text-slate-600">x{item.quantity}</p>
                                </div>
                            </div>
                        ))}
                    </div>

                    <div className="flex justify-between items-center pt-4 border-t border-dashed border-slate-200">
                        <span className="text-slate-500">Total Amount</span>
                        <span className="text-2xl font-bold text-orange-600">PKR {total}</span>
                    </div>
                </div>

                <div className="p-4 bg-slate-50 flex space-x-3">
                    <button
                        onClick={onClose}
                        disabled={isSubmitting}
                        className="flex-1 px-4 py-2.5 rounded-xl border border-slate-200 text-slate-700 font-medium hover:bg-slate-100 transition-colors disabled:opacity-50"
                    >
                        Cancel
                    </button>
                    <button
                        onClick={handleConfirm}
                        disabled={isSubmitting}
                        className="flex-1 px-4 py-2.5 rounded-xl bg-orange-600 text-white font-medium hover:bg-orange-700 transition-colors shadow-lg shadow-orange-200 disabled:opacity-50"
                    >
                        {isSubmitting ? 'Placing Order...' : 'Confirm Order'}
                    </button>
                </div>
            </div>
        </div>
    );
};

export default OrderModal;
