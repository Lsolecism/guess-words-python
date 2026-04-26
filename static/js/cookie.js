        function getCookie(name) {
            const cookieValue = document.cookie.split('; ').find(row => row.startsWith(name + '='));
            return cookieValue ? decodeURIComponent(cookieValue.substring(name.length + 1)) : '';
        }

        // 设置 cookie 值的函数
         function setCookie(name, value, options = {}) {
            options = {
                path: '/',
                ...options
            };

            if (options.expires instanceof Date) {
                options.expires = options.expires.toUTCString();
            }

            let updatedCookie = encodeURIComponent(name) + "=" + encodeURIComponent(value);

            for (let optionKey in options) {
                updatedCookie += "; " + optionKey;
                let optionValue = options[optionKey];
                if (optionValue !== true) {
                    updatedCookie += "=" + optionValue;
                }
            }

            document.cookie = updatedCookie;
        }

        // 删除 cookie 的函数
        function deleteCookie(name) {
            setCookie(name, "", {
                'max-age': -1
            });
        }