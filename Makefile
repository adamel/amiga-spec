PWD = $(shell pwd)
DIST ?= alma+epel-10-x86_64_v2
MOCK = mock --chain --localrepo=$(PWD)/mock-results
RPMBUILD = rpmbuild --define="_topdir $$PWD"

RPMSPEC = rpmspec --define="_topdir $(PWD)" -q --srpm
srpm_for = SRPMS/$(shell $(RPMSPEC) $(1)).rpm

AGCC_TAG = v16.2-rc27
RC_TAG = m68k-amigaos-gcc-$(AGCC_TAG)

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
AMITOOLS_GIT = fdc4d32d6cb418088771733cc82c379cd10ef4c4
AMITOOLS_URL = https://github.com/cnvogelg/amitools/archive/${AMITOOLS_GIT}/amitools-${AMITOOLS_GIT}.tar.gz
AMITOOLS_SRC = SOURCES/amitools-${AMITOOLS_GIT}.tar.gz
AMITOOLS_SRPM := $(call srpm_for,SPECS/amitools.spec)
SFDC_URL = https://github.com/AmigaPorts/sfdc/archive/refs/tags/${RC_TAG}/sfdc-${RC_TAG}.tar.gz
SFDC_SRC = SOURCES/sfdc-${RC_TAG}.tar.gz
SFDC_SRPM := $(call srpm_for,SPECS/sfdc.spec)
LHA_URL = https://github.com/AmigaPorts/lha/archive/refs/tags/${RC_TAG}/lha-${RC_TAG}.tar.gz
LHA_SRC = SOURCES/lha-${RC_TAG}.tar.gz
LHA_SRPM := $(call srpm_for,SPECS/lha.spec)
AGCC_URL = https://github.com/AmigaPorts/m68k-amigaos-gcc/archive/refs/tags/${AGCC_TAG}/m68k-amigaos-gcc-${AGCC_TAG}.tar.gz
AGCC_SRC = SOURCES/m68k-amigaos-gcc-${AGCC_TAG}.tar.gz
NETINC_URL = https://github.com/AmigaPorts/amiga-netinclude/archive/refs/tags/${RC_TAG}/amiga-netinclude-${RC_TAG}.tar.gz
NETINC_SRC = SOURCES/amiga-netinclude-${RC_TAG}.tar.gz
NDK_URL = https://aminet.net/dev/misc/NDK3.2.lha
NDK_SRC = SOURCES/NDK3.2.lha
NDK_SRPM := $(call srpm_for,SPECS/amigaos-m68k-ndk.spec)
BINUTILS_GIT = 557adb953723c1b56b2ac7d9a3d374d52ba1a3aa
BINUTILS_URL = https://github.com/adtools/amigaos-binutils-2.14/archive/${BINUTILS_GIT}/amigaos-binutils-2.14-${BINUTILS_GIT}.tar.gz
BINUTILS_SRC = SOURCES/amigaos-binutils-2.14-${BINUTILS_GIT}.tar.gz
BINUTILS_291_GIT = 6c305f791194ccdddfc6850b08046e5701411b2b
BINUTILS_291_URL = https://github.com/adtools/amigaos-binutils-2.9.1/archive/${BINUTILS_291_GIT}/amigaos-binutils-2.9.1-${BINUTILS_291_GIT}.tar.gz
BINUTILS_291_SRC = SOURCES/amigaos-binutils-2.9.1-${BINUTILS_291_GIT}.tar.gz
BINUTILS_SRPM := $(call srpm_for,SPECS/amigaos-m68k-binutils.spec)
GCC_GIT = 75a558d4cf5561d7db8c3be1280fb9e816f2a41c
GCC_URL = https://github.com/adtools/amigaos-gcc-2.95.3/archive/${GCC_GIT}/amigaos-gcc-2.95.3-${GCC_GIT}.tar.gz
GCC_SRC = SOURCES/amigaos-gcc-2.95.3-${GCC_GIT}.tar.gz
GCC_SRPM := $(call srpm_for,SPECS/amigaos-m68k-gcc.spec)
LIBNIX_GIT = e7bfc563a4dda18c2c0d9dd95f863a3bb6c2a356
LIBNIX_URL = https://github.com/adtools/libnix/archive/${LIBNIX_GIT}/libnix-${LIBNIX_GIT}.tar.gz
LIBNIX_SRC = SOURCES/libnix-${LIBNIX_GIT}.tar.gz
LIBNIX_SRPM := $(call srpm_for,SPECS/amigaos-m68k-libnix.spec)
CLIB2_TAG = V1_215
CLIB2_URL = https://github.com/adtools/clib2/archive/${CLIB2_TAG}/clib2-${CLIB2_TAG}.tar.gz
CLIB2_SRC = SOURCES/clib2-${CLIB2_TAG}.tar.gz
CLIB2_SRPM := $(call srpm_for,SPECS/amigaos-m68k-clib2.spec)
CROSS_URL = https://github.com/cahirwpz/amigaos-cross-toolchain/archive/7366ec9c00288a66baed6ad1d29f8efc554ab507/amigaos-cross-toolchain-7366ec9c00288a66baed6ad1d29f8efc554ab507.tar.gz
CROSS_SRC = SOURCES/amigaos-cross-toolchain-7366ec9c00288a66baed6ad1d29f8efc554ab507.tar.gz
CROSS_SRPM := $(call srpm_for,SPECS/amigaos-cross-toolchain.spec)

SOURCES = \
	${AMITOOLS_SRC} \
	${FD2PRAGMA_SRC} \
	${FD2SFD_SRC} \
	${FLEXCAT_SRC} \
	${SFDC_SRC} \
	${LHA_SRC} \
	${AGCC_SRC} \
	${NETINC_SRC} \
	${NDK_SRC} \
	${BINUTILS_SRC} \
	${BINUTILS_291_SRC} \
	${GCC_SRC} \
	${LIBNIX_SRC} \
	${CLIB2_SRC} \
	${CROSS_SRC}

SRPMS = \
	${FLEXCAT_SRPM} \
	${SFDC_SRPM} \
	${LHA_SRPM} \
	${FD2PRAGMA_SRPM} \
	${FD2SFD_SRPM} \
	${NDK_SRPM} \
	${BINUTILS_SRPM} \
	${GCC_SRPM} \
	${LIBNIX_SRPM} \
	${CLIB2_SRPM}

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

${SFDC_SRPM}: SPECS/sfdc.spec verified.stamp
	${RPMBUILD} -bs $<

${LHA_SRPM}: SPECS/lha.spec verified.stamp
	${RPMBUILD} -bs $<

${FD2PRAGMA_SRPM}: SPECS/fd2pragma.spec verified.stamp
	${RPMBUILD} -bs $<

${FD2SFD_SRPM}: SPECS/fd2sfd.spec verified.stamp
	${RPMBUILD} -bs $<

${NDK_SRPM}: SPECS/amigaos-m68k-ndk.spec verified.stamp
	${RPMBUILD} -bs $<

${BINUTILS_SRPM}: SPECS/amigaos-m68k-binutils.spec verified.stamp
	${RPMBUILD} -bs $<

${GCC_SRPM}: SPECS/amigaos-m68k-gcc.spec verified.stamp
	${RPMBUILD} -bs $<

${LIBNIX_SRPM}: SPECS/amigaos-m68k-libnix.spec verified.stamp
	${RPMBUILD} -bs $<

${CLIB2_SRPM}: SPECS/amigaos-m68k-clib2.spec verified.stamp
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

$(SFDC_SRC):
	wget $(SFDC_URL) -O $@

$(LHA_SRC):
	wget $(LHA_URL) -O $@

$(AGCC_SRC):
	wget $(AGCC_URL) -O $@

$(NETINC_SRC):
	wget $(NETINC_URL) -O $@

$(NDK_SRC):
	wget $(NDK_URL) -O $@

$(BINUTILS_SRC):
	wget $(BINUTILS_URL) -O $@

$(BINUTILS_291_SRC):
	wget $(BINUTILS_291_URL) -O $@

$(GCC_SRC):
	wget $(GCC_URL) -O $@

$(LIBNIX_SRC):
	wget $(LIBNIX_URL) -O $@

$(CLIB2_SRC):
	wget $(CLIB2_URL) -O $@

$(CROSS_SRC):
	wget $(CROSS_URL) -O $@


clean:
	rm -f verified.stamp ${SRPMS}
	rm -rf RPMS mock-results

distclean: clean
	rm -f ${SOURCES}
