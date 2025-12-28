import React, { useState, useEffect } from 'react';
import { Menu, UtensilsCrossed } from 'lucide-react';
import axios from 'axios';
import ChatInterface from './components/ChatInterface';
import MenuDrawer from './components/MenuDrawer';
import OrderModal from './components/OrderModal';

function App() {
    const [messages, setMessages] = useState([
        { role: 'assistant', content: 'Salam! I am Manu from The Ember Oven. How can I feed you today?' }
    ]);
    const [isMenuOpen, setIsMenuOpen] = useState(false);
    const [menu, setMenu] = useState(null);
    const [isLoading, setIsLoading] = useState(false);

    // Order state
    const [isOrderModalOpen, setIsOrderModalOpen] = useState(false);
    const [pendingOrder, setPendingOrder] = useState(null);

    useEffect(() => {
        fetchMenu();
    }, []);

    const fetchMenu = async () => {
        try {
            const res = await axios.get('http://localhost:8000/menu');
            setMenu(res.data);
        } catch (err) {
            console.error("Failed to fetch menu", err);
        }
    };

    const handleSendMessage = async (text) => {
        const newMessages = [...messages, { role: 'user', content: text }];
        setMessages(newMessages);
        setIsLoading(true);

        try {
            const res = await axios.post('http://localhost:8000/chat', { message: text });
            const aiResponse = res.data.response;

            // Check for action trigger (simple string check for now)
            // In a real app, backend would send structured data { message: "...", action: "..." }
            if (aiResponse.includes("action=create_order")) {
                // Mocking order parsing from the message or assuming fixed data for demo
                // since the current backend dummy response doesn't actually produce structured order data
                // We will trigger a demo order here
                const demoOrder = {
                    customerName: "Guest",
                    items: [{ id: "p001", size: "medium", quantity: 1 }, { id: "d001", quantity: 1 }],
                    total: 1300
                };
                setPendingOrder(demoOrder);
                setIsOrderModalOpen(true);

                // Add AI message without the raw action string if possible, or just add it
                setMessages(prev => [...prev, { role: 'assistant', content: "I've prepared your order. Please confirm!" }]);
            } else {
                setMessages(prev => [...prev, { role: 'assistant', content: aiResponse }]);
            }
        } catch (err) {
            setMessages(prev => [...prev, { role: 'assistant', content: "Sorry, I'm having trouble connecting to the kitchen." }]);
        } finally {
            setIsLoading(false);
        }
    };

    const confirmOrder = async () => {
        try {
            await axios.post('http://localhost:8000/orders', {
                customer_name: pendingOrder.customerName,
                items: pendingOrder.items
            });
            setIsOrderModalOpen(false);
            setMessages(prev => [...prev, { role: 'assistant', content: "Order placed successfully! It will be ready in 30-45 minutes." }]);
            setPendingOrder(null);
        } catch (err) {
            alert("Failed to place order");
        }
    };

    return (
        <div className="h-screen flex flex-col bg-slate-50 font-sans">
            {/* Header */}
            <header className="bg-white border-b border-slate-200 px-4 py-3 flex justify-between items-center shadow-sm z-10">
                <div className="flex items-center space-x-2">
                    <div className="bg-orange-600 p-2 rounded-xl text-white">
                        <UtensilsCrossed size={20} />
                    </div>
                    <h1 className="text-xl font-bold text-slate-800 tracking-tight">The Ember Oven</h1>
                </div>
                <button
                    onClick={() => setIsMenuOpen(true)}
                    className="p-2 hover:bg-slate-100 rounded-full text-slate-600 transition-colors"
                >
                    <Menu size={24} />
                </button>
            </header>

            {/* Main Chat Area */}
            <main className="flex-1 overflow-hidden relative">
                <ChatInterface
                    messages={messages}
                    onSendMessage={handleSendMessage}
                    isLoading={isLoading}
                />
            </main>

            {/* Drawers & Modals */}
            <MenuDrawer
                isOpen={isMenuOpen}
                onClose={() => setIsMenuOpen(false)}
                menu={menu}
            />

            <OrderModal
                isOpen={isOrderModalOpen}
                onClose={() => setIsOrderModalOpen(false)}
                items={pendingOrder?.items || []}
                total={pendingOrder?.total || 0}
                customerName={pendingOrder?.customerName}
                onConfirm={confirmOrder}
            />
        </div>
    );
}

export default App;
