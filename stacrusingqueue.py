import queue
st= queue.LifoQueue()
st.put(10)
st.put(20)
st.put(30)
print(st.get())
print(st.queue)