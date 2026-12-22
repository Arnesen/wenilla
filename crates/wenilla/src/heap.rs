//! The page's allocator: the standard library's own (dlmalloc), but growing the wasm memory in
//! large steps.
//!
//! The default asks the browser for 64 KiB at a time, and in Chrome each `memory.grow` costs more
//! the larger the memory already is: at 1 GB, 32 MB in 64 KiB steps took 414 ms, in one step
//! under 1 ms (`docs/PERFORMANCE.md`). Entering a city allocates hundreds of megabytes on the
//! page's one thread, so it froze for seconds in all.

use std::alloc::{GlobalAlloc, Layout};
use std::cell::UnsafeCell;

use dlmalloc::Dlmalloc;

/// A power of two. What a step leaves unused is address space the page has not touched yet.
const GROW_BYTES: usize = 16 * 1024 * 1024;

pub(crate) struct Heap(UnsafeCell<Dlmalloc>);

// The build has no wasm threads (AGENTS.md), so nothing else can be inside the allocator. A
// threaded build would need a lock here, hence the refusal below.
unsafe impl Sync for Heap {}
#[cfg(target_feature = "atomics")]
compile_error!("wenilla's heap has no lock: add one before building with wasm threads");

impl Heap {
    pub(crate) const fn new() -> Self {
        let mut heap = Dlmalloc::new();
        assert!(heap.set_granularity(GROW_BYTES));
        Self(UnsafeCell::new(heap))
    }
}

unsafe impl GlobalAlloc for Heap {
    unsafe fn alloc(&self, layout: Layout) -> *mut u8 {
        unsafe { (*self.0.get()).malloc(layout.size(), layout.align()) }
    }

    unsafe fn alloc_zeroed(&self, layout: Layout) -> *mut u8 {
        unsafe { (*self.0.get()).calloc(layout.size(), layout.align()) }
    }

    unsafe fn dealloc(&self, ptr: *mut u8, layout: Layout) {
        unsafe { (*self.0.get()).free(ptr, layout.size(), layout.align()) }
    }

    unsafe fn realloc(&self, ptr: *mut u8, layout: Layout, new_size: usize) -> *mut u8 {
        unsafe { (*self.0.get()).realloc(ptr, layout.size(), layout.align(), new_size) }
    }
}
