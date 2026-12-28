PWD = $(shell pwd)
DIST ?= alma+epel-10-x86_64_v2
MOCK = mock --chain --localrepo=$(PWD)/mock-results
RPMBUILD = rpmbuild --define="_topdir $$PWD"

RPMSPEC = rpmspec --define="_topdir $(PWD)" -q --srpm
srpm_for = SRPMS/$(shell $(RPMSPEC) $(1)).rpm

AGCC_TAG = v16.2-rc29
RC_TAG = m68k-amigaos-gcc-$(AGCC_TAG)
AGCC_VBCC_TAG = v16.2-rc28
RC28_TAG = m68k-amigaos-gcc-$(AGCC_VBCC_TAG)

AMINET_MIRRORS = \
	https://aminet.net \
	https://se.aminet.net \
	https://ftp.fau.de/aminet \
	http://de.aminet.net/aminet

define fetch_aminet
	@set -e; \
	for m in $(AMINET_MIRRORS); do \
		echo "Downloading $$m/$(1) -> $@"; \
		if curl -fsSL --retry 3 --retry-delay 2 "$$m/$(1)" -o "$@.tmp"; then \
			mv "$@.tmp" "$@"; \
			exit 0; \
		fi; \
		rm -f "$@.tmp"; \
	done; \
	echo "Failed to download $(1) from all Aminet mirrors" >&2; \
	exit 1
endef

FD2PRAGMA_GIT = 8c0f352c348a3252f84170eab737919372562e82
FD2PRAGMA_URL = https://github.com/adtools/fd2pragma/archive/${FD2PRAGMA_GIT}/fd2pragma-${FD2PRAGMA_GIT}.tar.gz
FD2PRAGMA_SRC = SOURCES/fd2pragma-${FD2PRAGMA_GIT}.tar.gz
FD2PRAGMA_SRPM := $(call srpm_for,SPECS/fd2pragma.spec)
FD2SFD_GIT = bd7e6dd24a87676fe48fcabdcacffb901cb5577c
FD2SFD_URL = https://github.com/adtools/fd2sfd/archive/${FD2SFD_GIT}/fd2sfd-${FD2SFD_GIT}.tar.gz
FD2SFD_SRC = SOURCES/fd2sfd-${FD2SFD_GIT}.tar.gz
FD2SFD_SRPM := $(call srpm_for,SPECS/fd2sfd.spec)
FLEXCAT_GIT = 38ad07cf0d2bb789826a929f4e6f7d26556414ff
FLEXCAT_URL = https://github.com/adtools/flexcat/archive/${FLEXCAT_GIT}/flexcat-${FLEXCAT_GIT}.tar.gz
FLEXCAT_SRC = SOURCES/flexcat-${FLEXCAT_GIT}.tar.gz
FLEXCAT_SRPM := $(call srpm_for,SPECS/flexcat.spec)
AMITOOLS_VER = 0.11.0
AMITOOLS_URL = https://github.com/cnvogelg/amitools/archive/refs/tags/v${AMITOOLS_VER}/amitools-${AMITOOLS_VER}.tar.gz
AMITOOLS_SRC = SOURCES/amitools-${AMITOOLS_VER}.tar.gz
AMITOOLS_SRPM := $(call srpm_for,SPECS/amitools.spec)
MACHINE68K_VER = 0.5.3
MACHINE68K_URL = https://github.com/cnvogelg/machine68k/archive/refs/tags/v${MACHINE68K_VER}/machine68k-${MACHINE68K_VER}.tar.gz
MACHINE68K_SRC = SOURCES/machine68k-${MACHINE68K_VER}.tar.gz
MACHINE68K_SRPM := $(call srpm_for,SPECS/python3-machine68k.spec)
SFDC_URL = https://github.com/AmigaPorts/sfdc/archive/refs/tags/${RC_TAG}/sfdc-${RC_TAG}.tar.gz
SFDC_SRC = SOURCES/sfdc-${RC_TAG}.tar.gz
SFDC_SRPM := $(call srpm_for,SPECS/sfdc.spec)
LHA_URL = https://github.com/AmigaPorts/lha/archive/refs/tags/${RC28_TAG}/lha-${RC28_TAG}.tar.gz
LHA_SRC = SOURCES/lha-${RC28_TAG}.tar.gz
LHA_SRPM := $(call srpm_for,SPECS/lha.spec)
IRA_URL = https://github.com/AmigaPorts/ira/archive/refs/tags/${RC28_TAG}/ira-${RC28_TAG}.tar.gz
IRA_SRC = SOURCES/ira-${RC28_TAG}.tar.gz
IRA_SRPM := $(call srpm_for,SPECS/ira.spec)
VASM_URL = https://github.com/AmigaPorts/vasm/archive/refs/tags/${RC28_TAG}/vasm-${RC28_TAG}.tar.gz
VASM_SRC = SOURCES/vasm-${RC28_TAG}.tar.gz
VASM_SRPM := $(call srpm_for,SPECS/vasm.spec)
VLINK_URL = https://github.com/AmigaPorts/vlink/archive/refs/tags/${RC28_TAG}/vlink-${RC28_TAG}.tar.gz
VLINK_SRC = SOURCES/vlink-${RC28_TAG}.tar.gz
VLINK_SRPM := $(call srpm_for,SPECS/vlink.spec)
VBCC_URL = https://github.com/AmigaPorts/vbcc/archive/refs/tags/${RC28_TAG}/vbcc-${RC28_TAG}.tar.gz
VBCC_SRC = SOURCES/vbcc-${RC28_TAG}.tar.gz
VBCC_SRPM := $(call srpm_for,SPECS/vbcc.spec)
VBCC_AMIGA_SRC = SOURCES/vbcc_target_m68k-amiga.lha
VBCC_KICK13_SRC = SOURCES/vbcc_target_m68k-kick13.lha
VBCC_TARGET_SRPM := $(call srpm_for,SPECS/amigaos-m68k-vbcc.spec)
VOLAMOS_VER = 0.28.0
VOLAMOS_URL = https://github.com/sidick/volamos/archive/refs/tags/v${VOLAMOS_VER}/volamos-${VOLAMOS_VER}.tar.gz
VOLAMOS_SRC = SOURCES/volamos-${VOLAMOS_VER}.tar.gz
VOLAMOS_SRPM := $(call srpm_for,SPECS/volamos.spec)
AGCC_URL = https://github.com/AmigaPorts/m68k-amigaos-gcc/archive/refs/tags/${AGCC_TAG}/m68k-amigaos-gcc-${AGCC_TAG}.tar.gz
AGCC_SRC = SOURCES/m68k-amigaos-gcc-${AGCC_TAG}.tar.gz
AGCC_VBCC_URL = https://github.com/AmigaPorts/m68k-amigaos-gcc/archive/refs/tags/${AGCC_VBCC_TAG}/m68k-amigaos-gcc-${AGCC_VBCC_TAG}.tar.gz
AGCC_VBCC_SRC = SOURCES/m68k-amigaos-gcc-${AGCC_VBCC_TAG}.tar.gz
NETINC_URL = https://github.com/AmigaPorts/amiga-netinclude/archive/refs/tags/${RC_TAG}/amiga-netinclude-${RC_TAG}.tar.gz
NETINC_SRC = SOURCES/amiga-netinclude-${RC_TAG}.tar.gz
NDK_URL = https://aminet.net/dev/misc/NDK3.2.lha
NDK_SRC = SOURCES/NDK3.2.lha
NDK_SRPM := $(call srpm_for,SPECS/amigaos-m68k-ndk.spec)
BINUTILS_URL = https://github.com/AmigaPorts/binutils-gdb/archive/refs/tags/${RC_TAG}/binutils-gdb-${RC_TAG}.tar.gz
BINUTILS_SRC = SOURCES/binutils-gdb-${RC_TAG}.tar.gz
BINUTILS_SRPM := $(call srpm_for,SPECS/amigaos-m68k-binutils.spec)
GDB_SRPM := $(call srpm_for,SPECS/amigaos-m68k-gdb.spec)
GCC_URL = https://github.com/AmigaPorts/gcc/archive/refs/tags/${RC_TAG}/gcc-${RC_TAG}.tar.gz
GCC_SRC = SOURCES/gcc-${RC_TAG}.tar.gz
GCC_SRPM := $(call srpm_for,SPECS/amigaos-m68k-gcc.spec)
GCC_LIBS_SRPM := $(call srpm_for,SPECS/amigaos-m68k-gcc-libs.spec)
NEWLIB_URL = https://github.com/AmigaPorts/newlib-cygwin/archive/refs/tags/${RC_TAG}/newlib-cygwin-${RC_TAG}.tar.gz
NEWLIB_SRC = SOURCES/newlib-cygwin-${RC_TAG}.tar.gz
NEWLIB_SRPM := $(call srpm_for,SPECS/amigaos-m68k-newlib.spec)
LIBNIX_URL = https://github.com/AmigaPorts/libnix/archive/refs/tags/${RC_TAG}/libnix-${RC_TAG}.tar.gz
LIBNIX_SRC = SOURCES/libnix-${RC_TAG}.tar.gz
LIBNIX_SRPM := $(call srpm_for,SPECS/amigaos-m68k-libnix.spec)
LIBNIX4_SRPM := $(call srpm_for,SPECS/amigaos-m68k-libnix4.spec)
LIBPTHREAD_URL = https://github.com/AmigaPorts/aros-stuff/archive/refs/tags/${RC_TAG}/aros-stuff-${RC_TAG}.tar.gz
LIBPTHREAD_SRC = SOURCES/aros-stuff-${RC_TAG}.tar.gz
LIBPTHREAD_SRPM := $(call srpm_for,SPECS/amigaos-m68k-libpthread.spec)
LIBDEBUG_URL = https://github.com/AmigaPorts/libdebug/archive/refs/tags/${RC_TAG}/libdebug-${RC_TAG}.tar.gz
LIBDEBUG_SRC = SOURCES/libdebug-${RC_TAG}.tar.gz
LIBDEBUG_SRPM := $(call srpm_for,SPECS/amigaos-m68k-libdebug.spec)
CLIB2_URL = https://github.com/AmigaPorts/clib2/archive/refs/tags/${RC_TAG}/clib2-${RC_TAG}.tar.gz
CLIB2_SRC = SOURCES/clib2-${RC_TAG}.tar.gz
CLIB2_SRPM := $(call srpm_for,SPECS/amigaos-m68k-clib2.spec)
IXEMUL_URL = https://github.com/AmigaPorts/ixemul/archive/refs/tags/${RC_TAG}/ixemul-${RC_TAG}.tar.gz
IXEMUL_SRC = SOURCES/ixemul-${RC_TAG}.tar.gz
IXEMUL_SRPM := $(call srpm_for,SPECS/amigaos-m68k-ixemul.spec)
CROSS_URL = https://github.com/cahirwpz/amigaos-cross-toolchain/archive/7366ec9c00288a66baed6ad1d29f8efc554ab507/amigaos-cross-toolchain-7366ec9c00288a66baed6ad1d29f8efc554ab507.tar.gz
CROSS_SRC = SOURCES/amigaos-cross-toolchain-7366ec9c00288a66baed6ad1d29f8efc554ab507.tar.gz
CROSS_SRPM := $(call srpm_for,SPECS/amigaos-cross-toolchain.spec)

SOURCES = \
	${AMITOOLS_SRC} \
	${MACHINE68K_SRC} \
	${FD2PRAGMA_SRC} \
	${FD2SFD_SRC} \
	${FLEXCAT_SRC} \
	${SFDC_SRC} \
	${LHA_SRC} \
	${IRA_SRC} \
	${VASM_SRC} \
	${VLINK_SRC} \
	${VBCC_SRC} \
	${VBCC_AMIGA_SRC} \
	${VBCC_KICK13_SRC} \
	${VOLAMOS_SRC} \
	${AGCC_SRC} \
	${AGCC_VBCC_SRC} \
	${NETINC_SRC} \
	${NDK_SRC} \
	${BINUTILS_SRC} \
	${GCC_SRC} \
	${NEWLIB_SRC} \
	${LIBNIX_SRC} \
	${LIBPTHREAD_SRC} \
	${LIBDEBUG_SRC} \
	${CLIB2_SRC} \
	${IXEMUL_SRC} \
	${CROSS_SRC}

SRPMS = \
	${FLEXCAT_SRPM} \
	${SFDC_SRPM} \
	${LHA_SRPM} \
	${IRA_SRPM} \
	${VASM_SRPM} \
	${VLINK_SRPM} \
	${VBCC_SRPM} \
	${VBCC_TARGET_SRPM} \
	${VOLAMOS_SRPM} \
	${MACHINE68K_SRPM} \
	${AMITOOLS_SRPM} \
	${FD2PRAGMA_SRPM} \
	${FD2SFD_SRPM} \
	${NDK_SRPM} \
	${BINUTILS_SRPM} \
	${GDB_SRPM} \
	${GCC_SRPM} \
	${NEWLIB_SRPM} \
	${LIBNIX_SRPM} \
	${LIBPTHREAD_SRPM} \
	${GCC_LIBS_SRPM} \
	${LIBDEBUG_SRPM} \
	${LIBNIX4_SRPM} \
	${CLIB2_SRPM} \
	${IXEMUL_SRPM}

all: verified.stamp
	@echo "All sources are downloaded, you can now run make build or make mockbuild"

mockbuild: srpms
	@to_build=""; \
	for srpm in ${SRPMS}; do \
		nvr=$$(basename "$$srpm" .src.rpm); \
		res="mock-results/results/${DIST}/$$nvr"; \
		if [ ! -f "$$res/success" ] || [ "$$srpm" -nt "$$res/success" ]; then \
			rm -rf "$$res"; \
			to_build="$$to_build $$srpm"; \
		fi; \
	done; \
	if [ -n "$$to_build" ]; then \
		${MOCK} -r ${DIST} $$to_build; \
	fi
	mkdir -p RPMS
	@for srpm in ${SRPMS}; do \
		nvr=$$(basename "$$srpm" .src.rpm); \
		find "mock-results/results/${DIST}/$$nvr" -maxdepth 1 -name '*.rpm' ! -name '*.src.rpm' -exec cp -p {} RPMS/ \; ; \
	done

build: srpms
	for srpm in ${SRPMS}; do \
		${RPMBUILD} --rebuild -ba $$srpm; \
	done

srpms: ${SRPMS}

${FLEXCAT_SRPM}: SPECS/flexcat.spec verified.stamp
	${RPMBUILD} -bs $<

${AMITOOLS_SRPM}: SPECS/amitools.spec verified.stamp
	${RPMBUILD} -bs $<

${MACHINE68K_SRPM}: SPECS/python3-machine68k.spec verified.stamp
	${RPMBUILD} -bs $<

${SFDC_SRPM}: SPECS/sfdc.spec verified.stamp
	${RPMBUILD} -bs $<

${LHA_SRPM}: SPECS/lha.spec verified.stamp
	${RPMBUILD} -bs $<

${IRA_SRPM}: SPECS/ira.spec verified.stamp
	${RPMBUILD} -bs $<

${VASM_SRPM}: SPECS/vasm.spec verified.stamp
	${RPMBUILD} -bs $<

${VLINK_SRPM}: SPECS/vlink.spec verified.stamp
	${RPMBUILD} -bs $<

${VBCC_SRPM}: SPECS/vbcc.spec verified.stamp
	${RPMBUILD} -bs $<

${VBCC_TARGET_SRPM}: SPECS/amigaos-m68k-vbcc.spec verified.stamp
	${RPMBUILD} -bs $<

${VOLAMOS_SRPM}: SPECS/volamos.spec verified.stamp
	${RPMBUILD} -bs $<

${FD2PRAGMA_SRPM}: SPECS/fd2pragma.spec verified.stamp
	${RPMBUILD} -bs $<

${FD2SFD_SRPM}: SPECS/fd2sfd.spec verified.stamp
	${RPMBUILD} -bs $<

${NDK_SRPM}: SPECS/amigaos-m68k-ndk.spec verified.stamp
	${RPMBUILD} -bs $<

${BINUTILS_SRPM}: SPECS/amigaos-m68k-binutils.spec verified.stamp
	${RPMBUILD} -bs $<

${GDB_SRPM}: SPECS/amigaos-m68k-gdb.spec verified.stamp
	${RPMBUILD} -bs $<

${GCC_SRPM}: SPECS/amigaos-m68k-gcc.spec verified.stamp
	${RPMBUILD} -bs $<

${GCC_LIBS_SRPM}: SPECS/amigaos-m68k-gcc-libs.spec verified.stamp
	${RPMBUILD} -bs $<

${NEWLIB_SRPM}: SPECS/amigaos-m68k-newlib.spec verified.stamp
	${RPMBUILD} -bs $<

${LIBNIX_SRPM}: SPECS/amigaos-m68k-libnix.spec verified.stamp
	${RPMBUILD} -bs $<

${LIBNIX4_SRPM}: SPECS/amigaos-m68k-libnix4.spec verified.stamp
	${RPMBUILD} -bs $<

${LIBPTHREAD_SRPM}: SPECS/amigaos-m68k-libpthread.spec verified.stamp
	${RPMBUILD} -bs $<

${LIBDEBUG_SRPM}: SPECS/amigaos-m68k-libdebug.spec verified.stamp
	${RPMBUILD} -bs $<

${CLIB2_SRPM}: SPECS/amigaos-m68k-clib2.spec verified.stamp
	${RPMBUILD} -bs $<

${IXEMUL_SRPM}: SPECS/amigaos-m68k-ixemul.spec verified.stamp
	${RPMBUILD} -bs $<

${CROSS_SRPM}: SPECS/amigaos-cross-toolchain.spec verified.stamp
	${RPMBUILD} -bs $<

verified.stamp: ${SOURCES} sources.sha256
	sha256sum -c sources.sha256 && touch $@

download: ${SOURCES} sources.sha256
	sha256sum -c sources.sha256 && touch $@

$(FD2PRAGMA_SRC):
	wget $(FD2PRAGMA_URL) -O $@

$(FD2SFD_SRC):
	wget $(FD2SFD_URL) -O $@

$(FLEXCAT_SRC):
	wget $(FLEXCAT_URL) -O $@

$(AMITOOLS_SRC):
	wget $(AMITOOLS_URL) -O $@

$(MACHINE68K_SRC):
	wget $(MACHINE68K_URL) -O $@

$(SFDC_SRC):
	wget $(SFDC_URL) -O $@

$(LHA_SRC):
	wget $(LHA_URL) -O $@

$(IRA_SRC):
	wget $(IRA_URL) -O $@

$(VASM_SRC):
	wget $(VASM_URL) -O $@

$(VLINK_SRC):
	wget $(VLINK_URL) -O $@

$(VBCC_SRC):
	wget $(VBCC_URL) -O $@

$(VBCC_AMIGA_SRC):
	$(call fetch_aminet,dev/c/vbcc_target_m68k-amiga.lha)

$(VBCC_KICK13_SRC):
	$(call fetch_aminet,dev/c/vbcc_target_m68k-kick13.lha)

$(VOLAMOS_SRC):
	wget $(VOLAMOS_URL) -O $@

$(AGCC_SRC):
	wget $(AGCC_URL) -O $@

$(AGCC_VBCC_SRC):
	wget $(AGCC_VBCC_URL) -O $@

$(NETINC_SRC):
	wget $(NETINC_URL) -O $@

$(NDK_SRC):
	$(call fetch_aminet,dev/misc/NDK3.2.lha)

$(BINUTILS_SRC):
	wget $(BINUTILS_URL) -O $@

$(GCC_SRC):
	wget $(GCC_URL) -O $@

$(NEWLIB_SRC):
	wget $(NEWLIB_URL) -O $@

$(LIBNIX_SRC):
	wget $(LIBNIX_URL) -O $@

$(LIBPTHREAD_SRC):
	wget $(LIBPTHREAD_URL) -O $@

$(LIBDEBUG_SRC):
	wget $(LIBDEBUG_URL) -O $@

$(CLIB2_SRC):
	wget $(CLIB2_URL) -O $@

$(IXEMUL_SRC):
	wget $(IXEMUL_URL) -O $@

$(CROSS_SRC):
	wget $(CROSS_URL) -O $@


clean:
	rm -f verified.stamp ${SRPMS}
	rm -rf RPMS mock-results

distclean: clean
	rm -f ${SOURCES}
