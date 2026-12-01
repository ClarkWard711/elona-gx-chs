#include <windows.h>
#include <stdio.h>
#include <stdlib.h>

typedef int (__stdcall *fn_ini)(int, const char*, int, int);
typedef int (__stdcall *fn_name)(int, const char*, int, int);
typedef int (__stdcall *fn_path)(int, const char*, int, int);
typedef int (__stdcall *fn_comp)(int, int, int, int);
typedef int (__stdcall *fn_getmes)(char*, int, int, int);
typedef int (__stdcall *fn_messize)(int*, int, int, int);
typedef int (__stdcall *fn_make)(int, const char*, int, int);

static void show_mes(fn_messize ms, fn_getmes gm) {
    int n = 0; ms(&n, 0, 0, 0);
    int sz = n + 16 > 65536 ? n + 16 : 65536;
    char *buf = (char*)calloc(1, sz);
    gm(buf, 0, 0, 0);
    printf("%s\n", buf);
    free(buf);
}

int main(int argc, char **argv) {
    const char *hsp = argc > 1 ? argv[1] : ".";
    const char *src = argc > 2 ? argv[2] : ".";
    char dll[1024]; snprintf(dll, sizeof dll, "%s\\hspcmp.dll", hsp);
    SetDllDirectoryA(hsp);
    HMODULE h = LoadLibraryA(dll);
    if (!h) { printf("LoadLibrary failed: %s (err %lu)\n", dll, GetLastError()); return 2; }
    fn_ini ini = (fn_ini)GetProcAddress(h, "_hsc_ini@16");
    fn_name objname = (fn_name)GetProcAddress(h, "_hsc_objname@16");
    fn_path compath = (fn_path)GetProcAddress(h, "_hsc_compath@16");
    fn_comp comp = (fn_comp)GetProcAddress(h, "_hsc_comp@16");
    fn_getmes getmes = (fn_getmes)GetProcAddress(h, "_hsc_getmes@16");
    fn_messize messize = (fn_messize)GetProcAddress(h, "_hsc3_messize@16");
    fn_make make = (fn_make)GetProcAddress(h, "_hsc3_make@16");
    if (!ini || !objname || !compath || !comp || !getmes || !messize || !make) {
        printf("missing export(s)\n"); return 3;
    }
    SetCurrentDirectoryA(src);
    char common[1024]; snprintf(common, sizeof common, "%s\\common\\", hsp);
    ini(0, "main.hsp", 0, 0);
    objname(0, "start.ax", 0, 0);
    compath(0, common, 0, 0);
    int rc = comp(0, 4, 0, 0);
    show_mes(messize, getmes);
    if (rc != 0) { printf("COMPILE FAILED rc=%d\n", rc); return 1; }
    printf("compile ok\n");
    char hspdir[1024]; snprintf(hspdir, sizeof hspdir, "%s\\", hsp);
    rc = make(0, hspdir, 0, 0);
    show_mes(messize, getmes);
    if (rc != 0) { printf("MAKE FAILED rc=%d\n", rc); return 1; }
    printf("make ok\n");
    return 0;
}
